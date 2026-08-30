# CLI Reference

> Full reference for the `vibe-skills` command-line interface.

## 1. Synopsis

```
vibe-skills <command> [options]
```

## 2. Commands

### discover

Discover official skill sources for all enabled providers.

```bash
vibe-skills discover [--provider <name>]
```

Writes results to `registry/providers.json`.

### search

Search the registry by query.

```bash
vibe-skills search <query> [--provider <name>] [--category <cat>] [--min-score <n>]
```

Searchable fields: name, description, category, provider, capability, trigger, framework, language, model, security status, quality score.

### list

List all skills.

```bash
vibe-skills list [--provider <name>] [--category <cat>] [--status <status>]
```

### inspect

Inspect a skill in detail.

```bash
vibe-skills inspect <skill-slug>
```

Prints metadata, sources, provenance, quality score, security status, dependencies, supported models, benchmark results, last updated.

### import

Import a skill from a source.

```bash
vibe-skills import <source>
```

`<source>` may be a Git URL, local directory, ZIP archive, or provider skill ID.

### normalize

Normalize a staged skill into Universal Skill Standard.

```bash
vibe-skills normalize <skill-slug>
```

### fuse

Fuse a skill family into a Universal Skill.

```bash
vibe-skills fuse <family>
```

### scan

Run the security pipeline on a skill.

```bash
vibe-skills scan <skill-slug>
```

Writes a report to `security/reports/<skill>-<timestamp>.json`.

### test

Run regression tests for a skill.

```bash
vibe-skills test <skill-slug> [--regression]
```

### benchmark

Run the benchmark suite for a skill.

```bash
vibe-skills benchmark <skill-slug> [--suite <category>] [--compare <other>] [--compare-sources] [--compare-models <ids>]
```

### update

Detect upstream changes and re-import.

```bash
vibe-skills update [--provider <name>]
```

### doctor

Verify platform health.

```bash
vibe-skills doctor
```

Checks: registry loaded, providers configured, security policies present, sandbox available, no quarantined skills blocking routing.

### export

Export the registry.

```bash
vibe-skills export --format <json|yaml|md> --output <path>
```

### install

Install a skill from the catalog into a target project.

```bash
vibe-skills install <skill-slug> --target <project-path>
```

### uninstall

Remove an installed skill from a target project.

```bash
vibe-skills uninstall <skill-slug> --target <project-path>
```

### publish

Publish a staged skill to the active registry.

```bash
vibe-skills publish <skill-slug>
```

Requires `security_status: scanned` (or `trusted`), `quality_score >= 60`, all tests passing.

### quarantine

Manually quarantine a skill.

```bash
vibe-skills quarantine <skill-slug> --reason <text>
```

### approve

Approve a quarantined skill with a documented reason.

```bash
vibe-skills approve <skill-slug> --reason <text>
```

## 3. Global Options

| Flag | Purpose |
|------|---------|
| `--config <path>` | Path to config directory (default: `./config`) |
| `--registry <path>` | Path to registry directory (default: `./registry`) |
| `--verbose` | Verbose output |
| `--quiet` | Suppress non-error output |
| `--no-color` | Disable color output |

## 4. Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | General error |
| 2 | Configuration error |
| 3 | Security violation |
| 4 | Network error |
| 5 | Quarantine required |

## 5. Examples

```bash
# Discover all providers
vibe-skills discover

# Search for Flutter skills
vibe-skills search "flutter"

# Inspect the fused debugging skill
vibe-skills inspect debugging

# Fuse the debugging family
vibe-skills fuse debugging

# Scan and benchmark
vibe-skills scan debugging
vibe-skills benchmark debugging

# Export the catalog
vibe-skills export --format md --output registry/SKILL_CATALOG.md
```
