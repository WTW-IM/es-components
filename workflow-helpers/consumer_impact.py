"""Inventory direct consumers and import evidence for a library upgrade."""

import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import PurePosixPath

API = "https://api.github.com"
ORG = "wtw-bdoim"
PACKAGES = (
    "es-components",
    "es-components-via-theme",
    "es-components-wtw-theme",
    "es-components-wtw-legacy-theme",
    "es-components-shared-types",
)
DEPENDENCY_SECTIONS = (
    "dependencies",
    "devDependencies",
    "peerDependencies",
    "optionalDependencies",
)
SOURCE_EXTENSIONS = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".mts", ".cts"}
EXCLUDED_DIRS = {"node_modules", "vendor", "dist", "build", "coverage", ".git"}
MAX_FILE_BYTES = 2 * 1024 * 1024
REPORT = "consumer-impact-report.json"


def api(path, token, accept="application/vnd.github+json"):
    request = urllib.request.Request(
        API + path,
        headers={
            "Authorization": "Bearer " + token,
            "Accept": accept,
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "es-components-consumer-impact",
        },
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code not in (429, 502, 503, 504) or attempt == 2:
                raise
            time.sleep(2**attempt)


def api_json(path, token):
    return json.loads(api(path, token))


def repositories(token):
    page = 1
    while True:
        batch = api_json(
            f"/orgs/{ORG}/repos?type=all&per_page=100&page={page}", token
        )
        if not batch:
            return
        yield from batch
        page += 1


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def comparison(from_ref, to_ref):
    commits = [
        git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}")
        for ref in (from_ref, to_ref)
    ]
    changed = git("diff", "--name-only", "--no-renames", *commits)
    changed_files = changed.splitlines()
    exports = {}
    for commit in commits:
        try:
            index = git("show", f"{commit}:packages/es-components/src/index.tsx")
        except subprocess.CalledProcessError:
            continue
        pattern = re.compile(
            r"export\s+(?:type\s+)?\{([^}]+)\}\s+from\s+['\"](\.[^'\"]+)['\"]",
            re.DOTALL,
        )
        for match in pattern.finditer(index):
            module = "packages/es-components/src/" + match.group(2).removeprefix("./")
            for entry in match.group(1).split(","):
                name = entry.strip().split(" as ")[-1].strip()
                if name:
                    exports.setdefault(module, set()).add(name)
    direct_exports = set()
    for changed_file in changed_files:
        for module, names in exports.items():
            if changed_file == module or any(
                changed_file == module + extension for extension in SOURCE_EXTENSIONS
            ):
                direct_exports.update(names)
    return {
        "from": commits[0],
        "to": commits[1],
        "changed_files": changed_files,
        "directly_changed_exports": sorted(direct_exports),
    }


def dependencies(manifest):
    found = []
    for section in DEPENDENCY_SECTIONS:
        entries = manifest.get(section, {})
        if not isinstance(entries, dict):
            raise ValueError(f"{section} is not an object")
        for name, version in entries.items():
            target = name
            if isinstance(version, str) and version.startswith("npm:"):
                target = version[4:].rsplit("@", 1)[0]
            if target in PACKAGES:
                found.append(
                    {"package": target, "dependency_name": name, "version": version, "section": section}
                )
    return found


def relevant_path(path):
    parts = PurePosixPath(path).parts
    return not any(part in EXCLUDED_DIRS for part in parts)


def import_evidence(text, package_names):
    # Evidence is deliberately conservative: it is not a JavaScript parser.
    found = []
    for name in sorted(package_names):
        pattern = re.compile(
            r"""(?:\b(?:import|export)\s+(?P<clause>[^;'"`]*?)\s+from\s*|"""
            r"""\b(?:import|require)\s*\(\s*|\bimport\s*)"""
            r"""['"]""" + re.escape(name) + r"""(?:/[^'"]*)?['"]"""
        )
        for match in pattern.finditer(text):
            clause = match.group("clause") or ""
            symbols = []
            named = re.search(r"\{([^}]+)\}", clause)
            if named:
                symbols = [
                    item.strip().removeprefix("type ").split(" as ")[0].strip()
                    for item in named.group(1).split(",")
                    if item.strip()
                ]
            found.append(
                {
                    "dependency_name": name,
                    "line": text.count("\n", 0, match.start()) + 1,
                    "named_imports": symbols,
                }
            )
    return found


def scan_archive(repo, token):
    owner, name = repo["full_name"].split("/", 1)
    archive_path = f"/repos/{urllib.parse.quote(owner)}/{urllib.parse.quote(name)}/tarball"
    request = urllib.request.Request(
        API + archive_path,
        headers={"Authorization": "Bearer " + token, "User-Agent": "es-components-consumer-impact"},
    )
    manifests = []
    with tempfile.TemporaryFile() as archive_file:
        with urllib.request.urlopen(request, timeout=120) as response:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                archive_file.write(chunk)
        archive_file.seek(0)
        with tarfile.open(fileobj=archive_file, mode="r:gz") as archive:
            for entry in archive:
                if not entry.isfile():
                    continue
                parts = PurePosixPath(entry.name).parts
                path = str(PurePosixPath(*parts[1:]))
                if len(parts) < 2 or not relevant_path(path):
                    continue
                is_manifest = PurePosixPath(path).name == "package.json"
                if not is_manifest:
                    continue
                if entry.size > MAX_FILE_BYTES:
                    raise ValueError(f"File exceeds {MAX_FILE_BYTES} bytes: {path}")
                stream = archive.extractfile(entry)
                if stream is None:
                    raise ValueError(f"Unable to read {path}")
                content = stream.read().decode("utf-8-sig")
                deps = dependencies(json.loads(content))
                if deps:
                    manifests.append({"path": path, "dependencies": deps})
        names = {dep["dependency_name"] for manifest in manifests for dep in manifest["dependencies"]}
        imports = []
        if names:
            archive_file.seek(0)
            with tarfile.open(fileobj=archive_file, mode="r:gz") as archive:
                for entry in archive:
                    if not entry.isfile():
                        continue
                    parts = PurePosixPath(entry.name).parts
                    if len(parts) < 2:
                        continue
                    path = str(PurePosixPath(*parts[1:]))
                    if not relevant_path(path) or PurePosixPath(path).suffix.lower() not in SOURCE_EXTENSIONS:
                        continue
                    if entry.size > MAX_FILE_BYTES:
                        raise ValueError(f"File exceeds {MAX_FILE_BYTES} bytes: {path}")
                    stream = archive.extractfile(entry)
                    if stream is None:
                        raise ValueError(f"Unable to read {path}")
                    for evidence in import_evidence(stream.read().decode("utf-8-sig"), names):
                        imports.append({"path": path, **evidence})
    return manifests, imports


def run(token, from_ref, to_ref, checkpoint=None):
    report = {
        "organization": ORG,
        "comparison": comparison(from_ref, to_ref),
        "complete": False,
        "repositories_scanned": 0,
        "consumers": [],
        "errors": [],
        "limitations": [
            "Only repositories visible to the token and their default branches are scanned.",
            "Only direct dependencies in package.json files are inventoried; transitive and non-npm consumers may be missed.",
            "Import matches are heuristic evidence, not proof of affected behavior or compatibility.",
            "All identified consumers are potentially affected; changes in shared code can have indirect effects.",
            "Directly changed exports cover only direct re-exports from the library entry point, not indirect changes.",
            "Dependency ranges are declarations, not necessarily installed versions.",
            "Generated/vendor directories and source files above the size limit are not analyzed.",
        ],
    }
    if checkpoint:
        checkpoint(report)
    try:
        for repo in repositories(token):
            print(f"Scanning {repo['full_name']}", flush=True)
            try:
                manifests, imports = scan_archive(repo, token)
                report["repositories_scanned"] += 1
                if manifests:
                    library_names = {
                        dep["dependency_name"]
                        for manifest in manifests
                        for dep in manifest["dependencies"]
                        if dep["package"] == "es-components"
                    }
                    imported_names = {
                        symbol
                        for item in imports
                        if item["dependency_name"] in library_names
                        for symbol in item["named_imports"]
                    }
                    report["consumers"].append(
                        {
                            "repository": repo["full_name"],
                            "default_branch": repo["default_branch"],
                            "manifests": manifests,
                            "imports": imports,
                            "direct_export_matches": sorted(
                                imported_names.intersection(report["comparison"]["directly_changed_exports"])
                            ),
                        }
                    )
            except (OSError, ValueError, UnicodeError, tarfile.TarError, KeyError) as error:
                report["errors"].append({"repository": repo["full_name"], "error": str(error)})
                print(f"Failed to scan {repo['full_name']}: {error}", file=sys.stderr, flush=True)
            if checkpoint:
                checkpoint(report)
    except (OSError, ValueError, KeyError) as error:
        report["errors"].append({"repository": None, "error": str(error)})
    if not report["repositories_scanned"] and not report["errors"]:
        report["errors"].append(
            {"repository": None, "error": "No repositories were visible to the token."}
        )
    report["complete"] = not report["errors"]
    if checkpoint:
        checkpoint(report)
    return report


def write_report(report):
    temporary = REPORT + ".tmp"
    with open(temporary, "w", encoding="utf-8") as output:
        json.dump(report, output, indent=2)
        output.write("\n")
    os.replace(temporary, REPORT)


def main():
    token = os.environ.get("GH_TOKEN")
    if not token:
        raise ValueError("Set CONSUMER_READ_TOKEN to a token with read access to the consumer organization.")
    report = run(token, os.environ["FROM_REF"], os.environ["TO_REF"], write_report)
    print(
        f"Scanned {report['repositories_scanned']} repositories; "
        f"found {len(report['consumers'])} potential consumers; "
        f"{len(report['errors'])} scan errors."
    )
    if report["errors"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
