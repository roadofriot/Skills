# Universal Skill Standard

> Provider-independent skill format and metadata schema.

## 1. Skill Layout

Every normalized Universal Skill follows the same on-disk layout:

```
<skill>/
├── SKILL.md          # Progressive disclosure, Level 2
├── metadata.json     # Schema-compliant metadata, Level 1
├── README.md         # Human-readable overview
├── references/       # Level 3 — external references
├── scripts/          # Level 3 — executable helpers (sandboxed)
├── examples/         # Level 3 — usage examples
└── tests/            # Regression + benchmark tests
```

### 1.1 File Roles

| File / Folder | Purpose | Loaded When |
|---------------|---------|-------------|
| `metadata.json` | Identity, capabilities, triggers, scores | Always (Level 1) |
| `SKILL.md` | Instruction body, workflows, rules, anti-patterns | When skill is selected (Level 2) |
| `README.md` | Human overview | Browsing / docs generation |
| `references/` | External docs, papers, links | When deep context needed (Level 3) |
| `scripts/` | Executable helpers | Sandboxed execution only (Level 3) |
| `examples/` | Usage examples | When demonstrations needed (Level 3) |
| `tests/` | Regression + benchmark tests | During `vibe-skills test` / `benchmark` |

## 2. Progressive Disclosure

To prevent context-window waste, skills are loaded in three levels:

- **Level 1 — metadata**. Only `metadata.json` is loaded into model context. Sufficient for routing decisions.
- **Level 2 — SKILL.md**. The instruction body is loaded when the skill is selected for execution.
- **Level 3 — references / scripts / examples**. Loaded on demand, only when the task requires deep context or executable helpers.

The Context Builder decides which level to load for each skill per task.

## 3. Metadata Schema

`metadata.json` MUST contain the following fields:

```yaml
name: string                    # unique slug, e.g. "core.architecture"
version: string                 # semantic version MAJOR.MINOR.PATCH
description: string             # one-paragraph summary
category: string                # core | ai | framework | database | devops | provider-specialization
domain: string                  # e.g. "backend", "frontend", "infra", "ai"
tags: [string]                  # free-form tags
triggers: [string]              # natural-language trigger phrases
capabilities: [string]          # machine-readable capability IDs
dependencies: [string]          # other skill slugs this skill depends on
required_tools: [string]        # tools required at execution time
supported_models: [string]      # "any" | list of model IDs
supported_agents: [string]      # which orchestrator agents can use this skill
sources:                        # one entry per upstream source
  - provider: string
    repository: string
    source_path: string
    commit: string
    version: string
    license: string
    retrieved_at: string        # ISO-8601 timestamp
    source_url: string
provenance:                     # full provenance record
  original_source: string
  original_version: string
  original_license: string
  upstream_commit: string
  import_date: string
  normalization_version: string
  fusion_history: [string]
  security_scan: string         # ref to security/reports/<id>.json
  benchmark_history: [string]
license: string                 # SPDX identifier or "proprietary"
security_status: string         # scanned | quarantined | trusted | untrusted
quality_score: number           # 0-100
confidence_score: number        # 0-100
last_verified: string           # ISO-8601
last_updated: string            # ISO-8601
status: string                  # draft | staging | published | deprecated
```

### 3.1 Required vs Optional Fields

All fields above are **required** for a `published` skill. For `draft` and `staging` skills, `quality_score`, `confidence_score`, `security_status`, and `last_verified` may be `null`.

## 4. SKILL.md Structure

```markdown
# <Skill Name>

## Description
One paragraph.

## When to Use
Trigger conditions.

## When NOT to Use
Anti-triggers.

## Workflow
Numbered steps.

## Rules
- Rule 1
- Rule 2

## Anti-Patterns
- Anti-pattern 1

## Examples
See examples/ folder.

## References
See references/ folder.

## Conflicts
Recorded conflicts from fusion (if any).
```

## 5. Skill Families

When multiple provider skills map to the same universal capability, they form a **skill family**:

```
debugging/
├── sources/
│   ├── anthropic/   # original Anthropic skill
│   ├── openai/      # original OpenAI skill
│   ├── google/      # original Google skill
│   └── community/   # original community skill
└── universal/
    ├── SKILL.md
    └── metadata.json   # fused universal skill
```

The `universal/` folder holds the fused result. `sources/` preserves originals for audit and A/B testing.

## 6. Naming Conventions

- Skill slug: `<category>.<name>` (e.g., `core.architecture`, `ai.rag`, `frameworks.nextjs`).
- Family slug: `<capability>` (e.g., `debugging`).
- Version: semantic `MAJOR.MINOR.PATCH`.
- File names: lowercase, kebab-case where multi-word.

## 7. Versioning

Each skill tracks five versions independently:

| Version Type | Bumped When |
|-------------|-------------|
| `source_version` | Upstream source releases a new version |
| `universal_version` | Normalized Universal Skill changes |
| `fusion_version` | Fusion logic produces a new merged result |
| `security_version` | Security scan outcome changes |
| `benchmark_version` | Benchmark results change |

All versions are recorded in `provenance.fusion_history`.

## 8. Compatibility

`supported_models` accepts either `"any"` or a list of model IDs. The Model Router filters skills by model compatibility before routing. `supported_agents` accepts orchestrator agent IDs: `planner`, `researcher`, `coder`, `reviewer`, `tester`, `debugger`, `security`, `docs`, `deployment`.

## 9. Restricted-Content Skills

If a skill's license forbids redistribution, the Universal Skill stores **only**:

- provider
- name
- description
- source URL
- license
- compatibility
- adapter / reference metadata

and provides an `install` mechanism that fetches the original at runtime where appropriate. The original content is never copied into the platform.
