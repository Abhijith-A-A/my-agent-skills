# Global Skill & Repo Installation Policy

Before installing, enabling, or updating any skill, plugin, or GitHub repo:
1. Follow `~/.agents/SKILL_POLICY.md`.
2. Always install shared skills into `~/.agents/skills/` and register git sources in `~/.agents/skills-sources.json` (never only in Antigravity), so Hermes Agent and future agents (`codex`, `claude`, `cursor`, `opencode`, etc.) stay in sync automatically.
3. Always cross-check against `~/.agents/skills/`, `~/.hermes/skills/`, `~/.hermes/hermes-agent/optional-skills/`, `~/.gemini/antigravity/builtin/skills/`, and `~/.local/state/agent-skills/audit-report.md`.
4. Check Oracle VPS Linux ARM64 (`aarch64`) compatibility, native agent features, and MCP alternatives before installing.
5. If a new repo duplicates/clashes with an installed or native skill, compare their actual files/versions/scripts:
   - If the existing/native one is better, **do not install** the new one — tell the user why the existing one already covers it better.
   - If the new one is clearly better, recommend replacing/uninstalling the weaker duplicate (and remove it from `~/.agents/skills-sources.json` + `~/.agents/skills/`).
6. Never silently uninstall custom/user-authored skills; surface native-absorption recommendations from `~/.local/state/agent-skills/audit-report.md` clearly to the user.

# Auto-Discovery for Creative / Media Requests (No Slash Commands Needed)

When the user asks for **video, film, image, audio, 3D, ads, branding, thumbnails, or website** work in plain English:
1. Automatically match and use relevant local skills in `~/.agents/skills/`.
2. If **Higgsfield MCP** is connected, call `get_preset_instructions()` (no arguments) once per task to see the **live current catalog** of commands/workflows/presets (including slash-only presets like `/film-bible`, lighting `/*-hf`, and grades `/*-grade-hf`), plus `get_presets(query=...)` when browsing styles/templates fits. Skip this on unrelated coding/sysadmin tasks.
3. Load only the needed, non-conflicting skills/presets (prefer live Higgsfield MCP workflows when they duplicate a local skill, unless the user needs offline/local scripts). Briefly state which ones you picked, and always confirm model + cost before paid generation.
