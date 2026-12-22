#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGENTS_DIR="${HOME}/.agents"
HUB_DIR="${AGENTS_DIR}/skills"
BIN_DIR="${HOME}/.local/bin"
STATE_DIR="${HOME}/.local/state/agent-skills"
WITH_CRON=0

for arg in "$@"; do
  case "$arg" in
    --with-cron) WITH_CRON=1 ;;
    -h|--help)
      echo "Usage: ./install.sh [--with-cron]"
      echo "  Copies custom-skills/ to ~/.agents/skills/, installs scripts to ~/.local/bin/,"
      echo "  pulls all public GitHub repos in skills-sources.json, and syncs all agents."
      echo "  --with-cron  Also add daily auto-update, audit, and 5-min sync cron jobs."
      exit 0
      ;;
  esac
done

mkdir -p "$HUB_DIR" "$BIN_DIR" "$STATE_DIR"

echo "1/4 Copying custom skills to ${HUB_DIR}..."
for d in "${REPO_DIR}/custom-skills"/*; do
  [ -d "$d" ] || continue
  name="$(basename "$d")"
  rm -rf "${HUB_DIR:?}/${name}"
  cp -R "$d" "${HUB_DIR}/${name}"
done

echo "2/4 Installing management scripts to ${BIN_DIR}..."
cp "${REPO_DIR}/scripts/skills-update" "${REPO_DIR}/scripts/skills-sync" "${REPO_DIR}/scripts/skills-audit" "$BIN_DIR/"
chmod +x "${BIN_DIR}/skills-update" "${BIN_DIR}/skills-sync" "${BIN_DIR}/skills-audit"

if [ -f "${AGENTS_DIR}/skills-sources.json" ]; then
  cp "${AGENTS_DIR}/skills-sources.json" "${AGENTS_DIR}/skills-sources.json.bak"
  echo "    Backed up existing skills-sources.json -> skills-sources.json.bak"
fi
cp "${REPO_DIR}/skills-sources.json" "${AGENTS_DIR}/skills-sources.json"
cp "${REPO_DIR}/SKILL_POLICY.md" "${AGENTS_DIR}/SKILL_POLICY.md"

echo "3/4 Pulling upstream GitHub skill repos and syncing all detected agents..."
"${BIN_DIR}/skills-update"

echo "4/4 Running initial audit..."
"${BIN_DIR}/skills-audit"

if [ "$WITH_CRON" -eq 1 ]; then
  echo "Configuring cron jobs for automatic daily updates & 5-min agent sync..."
  (
    crontab -l 2>/dev/null | grep -vE "skills-update|skills-audit|skills-sync" || true
    echo "15 4 * * * ${BIN_DIR}/skills-update >> ${STATE_DIR}/update.log 2>&1"
    echo "20 4 * * * ${BIN_DIR}/skills-audit >> ${STATE_DIR}/audit.log 2>&1"
    echo "*/5 * * * * ${BIN_DIR}/skills-sync --quiet >> ${STATE_DIR}/sync.log 2>&1"
  ) | crontab -
  echo "Cron jobs added."
else
  echo "Tip: re-run with ./install.sh --with-cron to enable daily auto-updates."
fi

echo "Done! All skills are installed in ~/.agents/skills/ and synced across detected agents."
echo "Note: For Hermes Agent, add 'external_dirs: [~/.agents/skills]' under skills: in ~/.hermes/config.yaml."
