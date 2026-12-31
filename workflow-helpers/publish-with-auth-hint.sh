#!/usr/bin/env bash
# Runs a publish command and, on an npm auth failure, adds an actionable annotation and step summary.
set -o pipefail

log="${RUNNER_TEMP:-/tmp}/publish.log"
status=0

"$@" 2>&1 | tee "$log" || status=$?

if [ "$status" -eq 0 ]; then
  if [[ -n "${PUBLISH_SUMMARY_FILE:-}" ]] && grep -q 'Successfully published:' "$log" && [[ ! -s "$PUBLISH_SUMMARY_FILE" ]]; then
    echo "::error title=Publish summary missing::Lerna published packages but did not create the publish summary required for OIDC verification."
    exit 1
  fi
  exit 0
fi

if grep -qE 'ENEEDAUTH|E401|E403|E404|OIDC' "$log"; then
  workflow_file=$(basename "${GITHUB_WORKFLOW_REF%%@*}")
  message="Publish failed with what looks like an npm auth error. Check each package's Trusted Publisher config on npmjs.com: repository ${GITHUB_REPOSITORY}, workflow filename ${workflow_file}, environment (canary-publish.yml only: canary), 'npm publish' allowed, and config not expired (first publish must succeed within 2 days). Also check id-token: write on the job, npm >= 11.5.1, and that package.json repository.url matches the repository."

  echo "::error title=npm auth failed::${message}"
  {
    echo "### npm auth failed"
    echo "${message}"
  } >> "${GITHUB_STEP_SUMMARY:-/dev/null}"
fi

exit "$status"
