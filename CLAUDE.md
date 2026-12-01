# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A collection of small, self-contained code tutorials shared on LinkedIn. There is no root-level build, test suite, linter, or CI. Each tutorial is an independent mini-project, and the code itself is teaching material: heavily commented scripts meant to be read top-to-bottom.

## Layout

Tutorials live at `tutorial/<category>/<subcategory>/<topic>/` (e.g. `tutorial/ai/llm/pydantic-ai/`, `tutorial/web/fastapi/sse/`). Each one is isolated: it has its own dependency manifest and lockfile, and nothing is shared between tutorials.

A typical tutorial contains:
- `README.md`: the article itself.
- `src/`: the example script(s).
- Toolchain files, depending on the language:
  - Python: `pyproject.toml` + `uv.lock` (managed by uv).
  - TypeScript (`mcp-apps`): `package.json` + `bun.lock` (managed by bun, built with Vite).
  - `mise.toml`, when present, pins the tool (`uv`, `bun`, or `python`).
- Some tutorials have no code at all (e.g. `tool/git/trunk-based-development`, which is README only).

## Commands

Always run these from inside the tutorial's own directory, never from the repo root.

Python tutorials (uv):
```zsh
mise install            # optional: installs the pinned uv/python
uv sync
source .venv/bin/activate
python src/<script>.py  # or e.g. `fastapi dev src/main.py` for the SSE tutorial
```

Bun/TypeScript (`tutorial/ai/llm/mcp-apps`):
```zsh
bun install
bun run build   # vite build (single-file HTML bundle)
bun run serve   # bun --watch src/server.ts
```

Each tutorial's README `## Usage` section has the exact run command. Some scripts need API keys (e.g. `ANTHROPIC_API_KEY` and `TYPESAFE_API_KEY` for pydantic-ai).

## Conventions when adding or editing a tutorial

- **A tutorial must take 5 minutes at most to read and run** (README and code together). Cut scope rather than go over: one core idea, the smallest example that shows it, and no side topics.
- Tutorial READMEs follow a fixed section order: `# Title`, `## What?`, `## How to use the tutorial?` (a bullet such as `- Script`, `- CLI`, or a Colab link), `## Requirements`, `## Installation`, `## Usage`, `## Resources`. Keep new tutorials in this shape.
- A new tutorial must also be added to the root `README.md`, in two places: under **📣 Latest articles** (newest first, keeping about 4 entries) and in the category tree under **📚 All tutorials by category**. Links are absolute GitHub URLs (`https://github.com/pabroux/mini-code-tutorials/tree/main/tutorial/...`).
- Scripts are explanatory first. Inline comments use a `# ↳ ...` style to annotate the line above, and module docstrings often include a "Try it:" block. Keep that style.
- Commit messages use Conventional Commits, with the tutorial as the scope, e.g. `docs(python argparse): ...`, `feat: add new tutorial for pydantic ai`, `docs(README): ...`.
