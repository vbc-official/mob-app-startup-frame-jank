#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="083"
SKILL_SLUG="mob-app-startup-frame-jank"
REPO_URL="https://github.com/vbc-official/mob-app-startup-frame-jank.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Target Framework" "Native iOS, Native Android, React Native, or Flutter."
  printf '  - %s: %s\n' "Baseline Metrics" "Current cold-start TTID/TTFD, frozen frames %, and slow frames %."
  printf '  - %s: %s\n' "Problematic Flows" "Specific screens, lists, or animations exhibiting stutter."
  printf '  - %s: %s\n' "Benchmark Devices" "Representative low/mid-tier Android and iOS test devices."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Before/after startup and scroll flamegraph comparison from release builds."
  printf '%s\n' "2. [ ] Deferred SDK initialization and Baseline Profile / Hermes / AOT configuration."
  printf '%s\n' "3. [ ] Virtualized list and downsampled image pipeline fixes."
  printf '%s\n' "4. [ ] Documented TTID, TTFD, and P95 frame-time measurements."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
