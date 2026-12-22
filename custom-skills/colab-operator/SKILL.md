---
name: colab-operator
description: Use when rendering Blender Cycles on Colab. Runs T4 GPU.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [colab, blender, cycles, gpu, rendering, t4]
    related_skills: []
---

# Colab Operator & Blender Cycles GPU Offload

Operate Google Colab environments via the `colab` CLI (`google-colab-cli`) to offload heavy Blender Cycles renders to a Colab GPU (`colab run --gpu T4`) or run general remote Python/shell workloads.

## When to Use
- Offloading heavy Blender Cycles renders to a remote Colab GPU (`colab run --gpu T4`).
- Provisioning, managing, or tearing down Google Colab CPU, GPU, or TPU sessions via `colab`.
- Running remote Python scripts, notebooks, or shell commands and syncing files with a Colab VM.

## Standing User Rule: Stop GPU Immediately
- **Always stop the Colab GPU immediately after rendering completes** so compute units are not wasted.
- Prefer `colab run --gpu T4 <script.py>` (without `--keep`) for one-shot renders because it provisions the VM, executes the script, and automatically tears down the VM on exit — even if the script errors.
- If a persistent session (`colab new --gpu T4 -s <name>`) is needed (e.g., to upload `.blend` files and download rendered outputs before teardown), run `colab stop -s <name>` immediately after retrieving the render artifacts (and in any error/cleanup path). Verify with `colab sessions` that no GPU runtime remains active.

## Blender Cycles GPU Offload Workflow
1. Pack external assets into the `.blend` file locally (`bpy.ops.file.pack_all()`) and save it.
2. For one-shot self-contained renders, use `colab run --gpu T4 render_job.py` (no `--keep`) so the VM auto-terminates when done.
3. For `.blend` upload + render + download:
   - Provision: `colab new --gpu T4 -s blender-render`
   - Upload `.blend`: `colab upload -s blender-render /local/scene.blend /content/scene.blend`
   - Install/extract headless Blender on the VM (if not already present) and render with Cycles CUDA/OPTIX on the T4 GPU via `colab exec -s blender-render -f render.py` or `colab ssh -s blender-render -- ...`.
   - Download outputs: `colab download -s blender-render /content/output.png /local/output.png`
   - **Immediately release the VM**: `colab stop -s blender-render`
4. Confirm zero lingering runtimes with `colab sessions`.

## Installation
If `colab` is not installed: `uv tool install google-colab-cli` or `pip install google-colab-cli`.

## Mental Model
- **A session == a live Jupyter kernel on a rented VM.** `colab new` allocates a billable VM; `colab stop` releases it. Sessions stay alive as long as the kernel is active.
- **Kernel state persists across `colab exec` / `colab repl` calls in the same session.** Each invocation reattaches to the same kernel and only closes the websocket on exit. `colab stop` and `colab restart-kernel` reset it.
- **Default working directory is `/content`.** Every `exec`/`repl`/`run` `cd`s there first; prefer absolute paths (`/content/...`) for file work. For `colab ls/rm/upload/download`, absolute `/content/...` paths work and the default `ls` path is `content`.
- **`colab` is fire-and-forget.** Each command authenticates, does one thing, and exits.

## Authentication
- Global flag `--auth={oauth2,adc}` (default `oauth2`). Pass `--auth=adc` *before* the subcommand: `colab --auth=adc new -s x`.
- **ADC setup** (`--auth=adc`, preferred for headless/agent use):
  ```bash
  gcloud auth application-default login \
      --scopes=openid,https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/userinfo.email,https://www.googleapis.com/auth/colaboratory
  ```
  All four scopes are required (`colaboratory` + `userinfo.email` for `colab.research.google.com`; `openid` + `cloud-platform` mandated by `gcloud`).
- **oauth2 setup** (default): triggers a browser consent flow on first use (cached in OS keyring; client config at `~/.colab-cli-oauth-config.json` or `-c PATH`).
- **Verify auth**: `colab sessions` (read-only) or `colab whoami` (prints active email, scopes, audience, expiry).
- **Do not confuse `colab auth` with CLI auth.** `colab auth` injects VM-side GCP creds into the kernel; it does not fix CLI 401/403 errors.

## Core Commands

### Provision
- `colab new -s <name>` (CPU), or add `--gpu T4|L4|G4|H100|A100` / `--tpu v5e1|v6e1`. Always pass `-s <name>`.
- **Gotcha**: an unrecognized `--gpu` silently falls back to `A100`. A `400` means no quota/entitlement — fall back to `--gpu T4` or CPU.

### Ephemeral One-Shot Jobs (`colab run`)
- `colab run [--gpu T4] [--tpu v6e1] [--keep] [-s NAME] script.py [args...]` = `new` + `exec` + `stop`. Never pass `--keep` unless explicitly requested.
- Exit codes propagate with CPython semantics (`sys.exit(0)` -> 0, `sys.exit(N)` -> N, uncaught exception / `sys.exit("msg")` -> 1).
- `[colab] ...` status goes to `stderr`; script output goes to `stdout`.
- Supports shebang `#!/usr/bin/env -S colab run --gpu T4`.
- Nonexistent script paths exit non-zero before allocating a VM.

### Execute
- Script: `colab exec -s <name> -f <script.py>` (reads locally, sends to kernel — no manual upload).
- Piped code: `echo "print(1)" | colab exec -s <name>`.
- Notebooks: `colab exec -s <name> -f nb.ipynb` (writes `<basename>_output.ipynb`).
- Images: `--output-image <path>` on `exec`/`repl` saves PNG/JPEG outputs to a known path.
- Shell: `colab ssh -s <name> -- <cmd>` runs in `/content` and exits with command status (add `</dev/null` when running from a terminal tool). For multi-line scripts, pipe to `colab ssh -s <name> -- bash`. If SSH is unavailable (no local `ssh`, no key, minimal `PATH`, or 429), fall back to `exec` with `!` or `%%bash` (use non-interactive flags like `apt-get -y`, and pass untrusted values via `--env NAME=VALUE` + Python `subprocess.run`).
- **Never run interactive commands from an agent**: `colab repl`, bare `colab ssh` without `-- CMD`, `colab auth`, and `colab drivemount` expect a TTY and will hang or allocate unintended runtimes.

### Packages, Inspection & Isolation
- `colab install -s <name> pkg1 pkg2` or `-r requirements.txt` (uses `uv pip install --system`, falling back to `pip`).
- `colab sessions` lists active assignments and prunes stale local entries (orphans show `[?]`).
- `colab status [-s <name>]` shows hardware, IDLE/BUSY, and last execution.
- `colab log -s <name> [-n 20] [-t TYPE]` / `-o summary.ipynb|.md|.txt|.jsonl`.
- `colab url -s <name>` prints a browser URL attached to the existing CLI session.
- Isolate parallel/agent runs with global `--config <path>` (e.g. `colab --config /tmp/agent.json new -s job`). Do not hand-edit `~/.config/colab-cli/sessions.json`.

## Recovery
- `404` / `401` / "Session not found" on `exec`: backend pruned the VM; run `colab sessions` and re-create with `colab new`.
- Timeout or wedged kernel: `colab restart-kernel -s <name>`, or `colab stop` then `colab new`.
