# Skill & Repo Governance Policy (All Agents)

Canonical policy for **Antigravity**, **Hermes Agent**, and any future coding agent (`codex`, `claude`, `cursor`, `opencode`, `copilot`, `windsurf`, `qwen`).

## 1. Shared Hub & Multi-Agent Install
- Install all reusable third-party skills into `~/.agents/skills/` (never only into one agent's private directory).
- Use `find-skills` (`npx skills find`) for **discovery only** — do not bypass this policy with bare `npx skills add`; always cross-check first and register vetted winners in `~/.agents/skills-sources.json`.
- Register git-backed skill repos in `~/.agents/skills-sources.json` so `~/.local/bin/skills-update` keeps them updated daily (`04:15 UTC`) and `~/.local/bin/skills-sync` mirrors them to all agents every 5 minutes.
- Install CLI tools via `uv tool install` (ARM64-safe) and add them to the daily `uv tool upgrade` cron (`04:25 UTC`).
- Prefer **official remote MCP servers** over heavy self-hosted stacks when free/better for this 2-vCPU Oracle VPS (`aarch64` / Linux ARM64).

## 2. Mandatory Cross-Check Before Installing Any New Skill or Repo
Before installing a new skill, plugin, or repo, **always**:
1. Check existing skills across:
   - `~/.agents/skills/` (shared hub)
   - `~/.hermes/skills/` (Hermes built-ins)
   - `~/.hermes/hermes-agent/optional-skills/` (Hermes optional skills)
   - `~/.gemini/antigravity/builtin/skills/` (Antigravity built-ins)
   - `~/.local/state/agent-skills/audit-report.md` (latest automated audit)
2. Verify **Oracle VPS Linux ARM64 (`aarch64`)** compatibility and headless/server suitability.
3. Check if the capability is already **natively available** in Antigravity or Hermes Agent, or better served by an official MCP server.
4. If the new skill **duplicates or overlaps** an existing skill:
   - Compare both honestly (inspect actual `SKILL.md`, scripts, version, maintenance activity, and real user feedback — never guess from stars alone).
   - **If the existing installed skill is better or native:** do **not** install the new one. Tell the user clearly that an existing/native skill already covers it and is better, naming both.
   - **If the new skill is clearly better:** install the new one, and remove/uninstall the weaker duplicate from `~/.agents/skills/` and `~/.agents/skills-sources.json` (confirm first before deleting custom user-authored skills).
   - **If they are genuinely complementary** (different phases/strengths): explain the overlap and let the user decide.

## 3. Native Absorption & Deprecation Checks
- `~/.local/bin/skills-audit` runs daily (`04:20 UTC`) after `skills-update` and writes `~/.local/state/agent-skills/audit-report.md`.
- Never silently delete a skill without alerting the user; instead, flag when a third-party skill becomes redundant with a native Hermes or Antigravity feature, compare versions (upstream may still be newer than a bundled port), and recommend uninstalling only when the native feature is equal or better.
- If a third-party repo is deprecated, archived, or stale (>180 days inactive) with an active better replacement, flag it for removal.

## 4. Auto-Discovery & Invocation of Skills & Higgsfield Presets (No Slash Commands Needed)
Whenever the user gives a plain-English request for **video, film, image, audio, 3D, ads, branding, thumbnails, or websites** (without typing slash commands):
1. Check matching **local skills** (`~/.agents/skills/` + agent built-ins) automatically.
2. If **Higgsfield MCP** is connected, call `get_preset_instructions()` (no arguments) to discover the **current live list** of server commands, workflows, and presets — including slash-only presets (e.g., `/film-bible`, lighting `/*-hf`, colour grades `/*-grade-hf`, etc.) — and `get_presets(query=...)` when a style/template gallery fits. (Skip calling it on unrelated coding/sysadmin requests to save context and latency.)
3. Load **only** the relevant, non-conflicting skill(s) and preset instruction(s) with `get_preset_instructions(preset=...)`. When a local skill and an MCP workflow cover the exact same job, prefer the **live server-maintained MCP workflow** unless the user asks for local/offline scripts.
4. Briefly name which skills/presets you selected, and **always confirm model + cost with the user before triggering any paid generation**.
