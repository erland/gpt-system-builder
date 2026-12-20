#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PYTHON="${PYTHON:-python3}"
VERSION="${1:-$(cat VERSION)}"
export PYTHONDONTWRITEBYTECODE=1
rm -rf build dist
"$PYTHON" scripts/lint_gpt_project.py
echo '== Canonical migration registry =='
"$PYTHON" scripts/validate_distribution_registry.py
"$PYTHON" scripts/validate_runtime_contract.py
"$PYTHON" scripts/validate_runtime_instruction.py .
"$PYTHON" scripts/validate_capability_discovery.py
"$PYTHON" scripts/run_e2e_capability_aware_degradation.py
"$PYTHON" -m unittest discover -s tests -v
"$PYTHON" scripts/validate_state_contracts.py
"$PYTHON" scripts/validate_improve_intake.py examples/improve-intake.example.md
E2E_TMP="$(mktemp -d)"
trap 'rm -rf "$E2E_TMP"' EXIT
cp -a evals/e2e/small-create evals/e2e/existing-system-change "$E2E_TMP/"
"$PYTHON" scripts/run_e2e_small_create_eval.py --scenario-root "$E2E_TMP/small-create"
"$PYTHON" scripts/run_e2e_existing_change_eval.py --scenario-root "$E2E_TMP/existing-system-change"
if [[ "${RUN_DOCKER_SCENARIO:-0}" == "1" ]]; then
  cp -a evals/e2e/docker-coolify "$E2E_TMP/"
  "$PYTHON" scripts/run_e2e_docker_coolify_eval.py --scenario-root "$E2E_TMP/docker-coolify"
fi
"$PYTHON" scripts/build_distributions.py --version "$VERSION"
"$PYTHON" scripts/validate_distributions.py
"$PYTHON" scripts/validate_generated_delivery.py --project-root . --dist-dir dist --version "$VERSION" --require-current-targets
"$PYTHON" scripts/verify_skill_packages.py "$VERSION"

"$PYTHON" scripts/validate_distribution_registry.py
printf 'PASS: migrated CI pipeline\n'
