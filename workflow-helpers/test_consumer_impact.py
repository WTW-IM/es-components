import importlib.util
import io
import json
import tarfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "consumer_impact", Path(__file__).with_name("consumer_impact.py")
)
impact = importlib.util.module_from_spec(spec)
spec.loader.exec_module(impact)


def archive(entries):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        for path, content in entries.items():
            data = content.encode()
            info = tarfile.TarInfo("snapshot/" + path)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    return buffer.getvalue()


class ConsumerImpactTests(unittest.TestCase):
    def test_comparison_maps_both_versions_of_direct_exports(self):
        index = "export { default as Button, ButtonProps } from './components/Button';"
        with patch.object(impact, "git", side_effect=[
            "base", "target", "packages/es-components/src/components/Button.tsx", index, index
        ]):
            result = impact.comparison("old", "new")
        self.assertEqual(result["directly_changed_exports"], ["Button", "ButtonProps"])

    def test_dependency_sections_and_aliases(self):
        result = impact.dependencies(
            {"dependencies": {"ui": "npm:es-components@^21", "other": "1"},
             "peerDependencies": {"es-components-wtw-theme": "^21"}}
        )
        self.assertEqual([item["package"] for item in result], [
            "es-components", "es-components-wtw-theme"
        ])
        self.assertEqual(result[0]["dependency_name"], "ui")

    def test_scan_finds_nested_manifest_and_imports_not_vendor(self):
        data = archive({
            "app/package.json": json.dumps({"dependencies": {"es-components": "^21"}}),
            "app/src/view.tsx": "import {\n Button as PrimaryButton,\n type IconName\n} from 'es-components';\n",
            "app/node_modules/ignored.js": "import { Modal } from 'es-components';",
        })
        with patch.object(impact.urllib.request, "urlopen", return_value=io.BytesIO(data)):
            manifests, imports = impact.scan_archive(
                {"full_name": "wtw-bdoim/app"}, "token"
            )
        self.assertEqual(manifests[0]["path"], "app/package.json")
        self.assertEqual(len(imports), 1)
        self.assertEqual(imports[0]["named_imports"], ["Button", "IconName"])
        self.assertEqual(imports[0]["line"], 1)

    def test_failed_repository_is_not_reported_as_complete(self):
        repo = {"full_name": "wtw-bdoim/app", "default_branch": "main"}
        with patch.object(impact, "comparison", return_value={"directly_changed_exports": []}), \
             patch.object(impact, "repositories", return_value=[repo]), \
             patch.object(impact, "scan_archive", side_effect=ValueError("broken archive")):
            report = impact.run("token", "a", "b")
        self.assertFalse(report["complete"])
        self.assertEqual(report["errors"][0]["repository"], "wtw-bdoim/app")

    def test_unmatched_and_namespace_imports_are_not_fabricated(self):
        result = impact.import_evidence(
            "import * as ui from 'es-components';\n"
            "const button = require('es-components/Button');\n"
            "import { X } from 'es-components-other';",
            {"es-components"},
        )
        self.assertEqual(len(result), 2)
        self.assertTrue(all(not item["named_imports"] for item in result))

    def test_partial_checkpoint_and_matching_exports(self):
        repo = {"full_name": "wtw-bdoim/app", "default_branch": "main"}
        manifests = [{"path": "package.json", "dependencies": [
            {"dependency_name": "ui", "package": "es-components"},
        ]}]
        imports = [{"dependency_name": "ui", "named_imports": ["Button"]}]
        checkpoints = []
        with patch.object(impact, "comparison", return_value={"directly_changed_exports": ["Button"]}), \
             patch.object(impact, "repositories", return_value=[repo]), \
             patch.object(impact, "scan_archive", return_value=(manifests, imports)):
            report = impact.run(
                "token", "a", "b", lambda value: checkpoints.append(value["complete"])
            )
        self.assertEqual(checkpoints, [False, False, True])
        self.assertEqual(report["consumers"][0]["direct_export_matches"], ["Button"])

    def test_no_visible_repositories_is_an_error(self):
        with patch.object(impact, "comparison", return_value={"directly_changed_exports": []}), \
             patch.object(impact, "repositories", return_value=[]):
            report = impact.run("token", "a", "b")
        self.assertFalse(report["complete"])
        self.assertIn("No repositories", report["errors"][0]["error"])


if __name__ == "__main__":
    unittest.main()
