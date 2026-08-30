# Quickstart

> 5-minute onboarding for the Universal Vibe Coding Skill Platform.

## Prerequisites

- Node.js 20+ (for CLI)
- Python 3.10+ (for engines and tests)
- Optional: Docker (for sandboxed skill script execution)

## 1. Install the CLI

```bash
cd vibe-coding-skill-platform/cli
pip install -e .
```

## 2. Verify Health

```bash
vibe-skills doctor
```

Expected output: registry loaded, providers configured, security policies present, no quarantined skills.

## 3. Discover Sources

```bash
vibe-skills discover
```

Discovers official skill sources for all enabled providers and writes results to `registry/providers.json`.

## 4. Search for a Skill

```bash
vibe-skills search "flutter saas supabase"
```

Returns matching skills with quality scores and security status.

## 5. Inspect a Skill

```bash
vibe-skills inspect core/architecture
```

Prints metadata, sources, provenance, quality score, and security status.

## 6. Import a Skill

```bash
vibe-skills import https://github.com/example/skill-repo
```

Clones (when permitted), parses, normalizes, scans, and stages the skill.

## 7. Fuse a Skill Family

```bash
vibe-skills fuse debugging
```

Combines provider skills for `debugging` into a Universal Skill, records conflicts, and runs quality scoring.

## 8. Benchmark

```bash
vibe-skills benchmark debugging
```

Runs the benchmark suite for the fused skill and stores results.

## 9. Export

```bash
vibe-skills export --format json --output registry/export.json
```

Exports the full registry as machine-readable JSON.

## Next Steps

- [`docs/INSTALLATION.md`](INSTALLATION.md) — full installation guide
- [`docs/CLI_REFERENCE.md`](CLI_REFERENCE.md) — full CLI reference
- [`docs/CREATING_SKILLS.md`](CREATING_SKILLS.md) — author a Universal Skill
