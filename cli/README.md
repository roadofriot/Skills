# vibe-skills CLI

> Command-line interface for the Universal Vibe Coding Skill Platform.

## Install

```bash
cd cli
pip install -e .
```

## Usage

See [`docs/CLI_REFERENCE.md`](../docs/CLI_REFERENCE.md) for the full reference.

## Commands

```
vibe-skills discover [--provider <name>]
vibe-skills search <query>
vibe-skills list [--provider <name>] [--category <cat>] [--status <status>]
vibe-skills inspect <skill>
vibe-skills import <source>
vibe-skills normalize <skill>
vibe-skills fuse <family>
vibe-skills scan <skill>
vibe-skills test <skill> [--regression]
vibe-skills benchmark <skill> [--suite <cat>] [--compare <other>]
vibe-skills update [--provider <name>]
vibe-skills doctor
vibe-skills export --format <json|yaml|md> --output <path>
vibe-skills install <skill> --target <path>
vibe-skills uninstall <skill> --target <path>
vibe-skills publish <skill>
vibe-skills quarantine <skill> --reason <text>
vibe-skills approve <skill> --reason <text>
```

## Implementation Status

The CLI is a working skeleton that reads from `registry/*.json`. Engine
integration (importer, fusion, security scanner, benchmark runner) is wired
through the command stubs; full engine implementations are added incrementally
per the implementation plan.
