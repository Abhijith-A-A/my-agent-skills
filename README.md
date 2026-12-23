# My Agent Skills (Shared Cross-Agent Hub)

Portable, secret-free setup for **97+ AI agent skills** shared across **Antigravity, Hermes Agent, Claude Code, Codex, Cursor, OpenCode, Copilot CLI, Windsurf, and Qwen Code**.

## What's Inside
- **`custom-skills/` (26 skills)** — Curated AI filmmaking, video directing, previz, acting, voice, and Colab GPU skills that aren't in standalone public GitHub repos.
- **`skills-sources.json`** — **18 public upstream GitHub skill repos** (Remotion, Three.js, Vercel, Impeccable, Taste Skill, UI/UX Pro Max, Emil Kowalski, Archify, Humanizer, Last30days, Matt Pocock, Superpowers, Karpathy Guidelines, Caveman, Ponytail, i-have-adhd, `find-skills`, `higgsfield-ai/skills`). Friends pull the **latest live versions** straight from GitHub.
- **`scripts/`** — `skills-update`, `skills-sync`, `skills-audit`.
- **`SKILL_POLICY.md`** — Cross-check & native-absorption rules + auto-discovery rule for Higgsfield MCP presets.
- **`install.sh`** — One-command installer for Linux / macOS / WSL.

## Quick Install (Friends)
```bash
git clone <YOUR-REPO-URL> my-agent-skills
cd my-agent-skills
./install.sh --with-cron
```
*(Requires `git` and `python3`. Omit `--with-cron` if you don't want automatic daily updates.)*

## Agent Notes
- **Antigravity, Claude Code, Codex, Cursor, OpenCode, Copilot, Windsurf, Qwen:** automatically symlinked from `~/.agents/skills/` every 5 minutes by `skills-sync`.
- **Hermes Agent:** add under `skills:` in `~/.hermes/config.yaml`:
  ```yaml
  skills:
    external_dirs:
      - ~/.agents/skills
  ```
- **Optional MCP Servers (free/remote, add separately per agent):**
  - **Firecrawl (keyless free tier):** `https://mcp.firecrawl.dev/v2/mcp`
  - **Higgsfield (requires own account OAuth):** `https://mcp.higgsfield.ai/mcp`
- **Optional CLI Tools (via `uv tool install`):** `agent-reach`, `yt-dlp`

## No Secrets Included
This bundle contains **zero** API keys, OAuth tokens, `.env` files, personal memories, or account credentials. Each user signs in to their own accounts separately.

## Optional Global Instruction Files (`configs/`)
Copy whichever matches your agent (not overwritten automatically by `install.sh`):
- **`configs/SOUL.md`** → `~/.hermes/SOUL.md` (direct, no-fluff Hermes personality)
- **`configs/GEMINI.md`** → `~/.gemini/config/GEMINI.md` (Antigravity global skill policy + Higgsfield preset auto-discovery)
- **`configs/USER.template.md`** → reference template for `~/.hermes/memories/USER.md` (or adapt into `~/.claude/CLAUDE.md` / `~/.codex/AGENTS.md`)
