---
name: vibe-skills
description: >-
  Interact with the Universal Vibe Coding Skill Fusion Platform using the
  vibe-skills CLI, verifying skills, running scans, fusing families, and
  integrating with agent workflows.
---

# Universal Vibe Coding Skill Platform Workflow

This skill teaches the agent how to run, modify, verify, and leverage the Universal Vibe Coding Skill Fusion Platform.

## Core Commands

Always verify the platform health before running other actions:
`python3 cli/vibe_skills.py doctor`

### 1. Searching, Inspecting, and Detecting Skills
- Search for a capability:
  `python3 cli/vibe_skills.py search <query>`
- Inspect skill metadata:
  `python3 cli/vibe_skills.py inspect <skill_name>`
- Auto-detect active skills in a project:
  `python3 cli/vibe_skills.py detect --target <path_to_project>`

### 2. Security Scanning and Sandbox Execution
- Run security scanning:
  `python3 cli/vibe_skills.py scan <skill_name>`
- If a skill contains custom scripts, they must be executed within the Docker sandbox:
  1. Build the sandbox image:
     `docker build -t vibe-sandbox security/sandbox/`
  2. The runner will invoke the script inside `vibe-sandbox` with resource limits (1 CPU, 512 MB memory, 60s timeout, no network).

### 3. Fusing Skills
- When merging provider-specific skills (e.g. `codex-debugging`, `claude-debugging`) into a universal skill:
  `python3 cli/vibe_skills.py fuse <family>`

### 4. Running Regression Tests and Benchmarks
- Run unit tests:
  `pytest tests/ -v`
- Run regression checks on a skill:
  `python3 cli/vibe_skills.py test <skill_name> --regression`
- Run benchmarks:
  `python3 cli/vibe_skills.py benchmark <skill_name>`

## Integration Procedures

- **Claude Code**: Expose skills by placing symlinks to `skills/core/*` inside `.claude/skills/` and reference in `CLAUDE.md`.
- **Cursor IDE**: Reference in `.cursorrules` to instruct the model to use the CLI search tools.
- **Model Context Protocol (MCP)**: Expose using `mcp_server.py`.
