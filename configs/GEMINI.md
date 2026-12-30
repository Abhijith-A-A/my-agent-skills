# Universal Cross-Agent System Changes Rule

Whenever the user asks to change how the system or agents work:
1. Apply the change universally across **all currently installed and future AI agents/harnesses** — never only in the single agent where the request was made (update Antigravity's `~/.gemini/config/GEMINI.md`, Hermes's `~/.hermes/memories/USER.md`, and the shared `~/.agents/AGENTS.md` standard).
2. Write the rule in a **commonly compatible, agent-agnostic way** (no hardcoded paths, tool-specific internals, or agent-only folders) so the exact same intent works identically on every agent — whether invoked from Antigravity, Hermes, or any future agent.

# Fresh-Slate Isolation Rule (No-Project Chats)

When a chat is opened without a project folder:
1. Treat it as completely independent and start fresh from scratch, deriving everything strictly from this chat's prompt and attachments.
2. Do not search, read, reference, or reuse unrelated prior outputs, folders, or files anywhere on disk unless the user explicitly asks to use or continue them.
3. Place any new generated files or builds inside a brand-new, uniquely named subfolder so work stays isolated.
4. Do not change the default shared-folder behavior of named project folders and their subfolders.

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

# Scene-by-Scene Production Rule

For multi-scene film, commercial, previz, and prompt production:
1. Work strictly **one scene at a time**: build previz/plan → review & iterate until the user approves that scene → only then move to the next scene.
2. Never batch-render, batch-build, or write prompts for multiple sequential scenes in a single shot unless the user explicitly asks for a batch — sequential scenes depend on the approved style, pacing, and continuity of the scene before them.
3. Tailor camera movement and transitions to what fits each individual scene instead of forcing one camera style (e.g., orbital speed-ramps) across the entire film.

# Shared Previz Base & Continuity Rule

For multi-clip film previz (including *Go Separate Ways*):
1. Always build new sequential clips by importing/extending one shared base framework (`garage_base.mjs` / `garage_base.py` in the project directory) rather than duplicating or rebuilding the set/characters per clip — interior geometry and character seating anchors must stay 100% consistent as a single continuous piece.
2. Never add window lighting or floor light patches in previz renders; keep flat neutral diagnostic shading.
3. Read `~/.agents/PREVIZ_MEMORY.md` and project `AGENTS.md` before building any clip previz or Seedance prompt (for *Go Separate Ways*: SC sits flush against the Maruti 800 lower right door at `(-0.05, 3.72, rz=90°)` facing `+X` toward the window wall, MC sits against the far brick wall at `(0.48, 5.88, rz=-8°)`, `@knife` stays beside MC at `(0.16, 5.63)`, shutter gap stays empty, always spell `Seedance`, all dialogue in Hindi).
4. Never drop script beats to cram into 30 s (push overflow to the next 30 s clip). Auto-upload every verified previz MP4 to Higgsfield My Elements as `@previz-clip-<N>` immediately without asking permission, and replace/remove the old video on any previz iteration so the user only ever tags it. Output ONLY the clickable previz video link and the fenced Seedance prompt in chat — zero extra prose, shot lists, or status bloat.

# Web Search Routing & Tool Disclosure Rule

For web search, scraping, and online research:
1. Route by task instead of running multiple search services at once (unless the user explicitly asks for deep research or cross-verification):
   - Simple / factual quick lookup → native web search
   - Complex / ambiguous / freshness-sensitive quick lookup, deeper semantic search, and deep research → **Exa**
   - Scraping or parsing a specific URL → **Firecrawl**
   - Continuous web monitoring / change tracking → **Parallel**
2. Whenever an external search/scraping tool (such as Exa, Firecrawl, or Parallel) is used, briefly state which tool was used in the reply. Do **not** announce the tool when using native web search.


# Auto-Host Live Preview Rule (Websites)

Whenever building or updating a website or web app:
1. Automatically host a live preview immediately without asking permission first — use the fastest temporary preview or static hosting option available so the user can view the rendered site right away instead of reading code.
2. Return the live clickable preview URL prominently at the top of the reply.
