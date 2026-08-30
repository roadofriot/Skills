# Creating Skills

> How to author a Universal Skill.

## 1. When to Author a New Skill

Author a new Universal Skill when:
- No existing skill covers the capability.
- Existing skills are low-quality or quarantined.
- You need a project-specific skill not in the public catalog.

Do NOT author a new skill if an existing one can be extended.

## 2. Skill Layout

```
skills/<category>/<name>/
├── SKILL.md
├── metadata.json
├── README.md
├── references/
├── scripts/
├── examples/
└── tests/
```

Categories: `core`, `ai`, `frameworks`, `databases`, `devops`, `nvidia-specialization`, `anthropic-specialization`, `openai-specialization`, `google-specialization`.

## 3. metadata.json

```json
{
  "name": "core.architecture",
  "version": "1.0.0",
  "description": "Design end-to-end system architecture for a project.",
  "category": "core",
  "domain": "architecture",
  "tags": ["architecture", "system-design", "design"],
  "triggers": [
    "design the architecture",
    "system design",
    "service boundaries"
  ],
  "capabilities": ["architecture.design", "system.partitioning"],
  "dependencies": ["core.requirement-analysis"],
  "required_tools": ["file-read", "file-write"],
  "supported_models": ["any"],
  "supported_agents": ["planner", "architect"],
  "sources": [],
  "provenance": {
    "original_source": "authored",
    "original_version": "1.0.0",
    "original_license": "MIT",
    "upstream_commit": null,
    "import_date": "<ISO-8601>",
    "normalization_version": "1.0.0",
    "fusion_history": [],
    "security_scan": null,
    "benchmark_history": []
  },
  "license": "MIT",
  "security_status": "untrusted",
  "quality_score": null,
  "confidence_score": null,
  "last_verified": null,
  "last_updated": "<ISO-8601>",
  "status": "draft"
}
```

## 4. SKILL.md Template

```markdown
# <Skill Name>

## Description
One paragraph describing what the skill does.

## When to Use
- Trigger condition 1
- Trigger condition 2

## When NOT to Use
- Anti-trigger 1

## Workflow
1. Step one
2. Step two
3. Step three

## Rules
- Rule 1
- Rule 2

## Anti-Patterns
- Anti-pattern 1

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None. (Or record conflicts if this skill was fused.)
```

## 5. Scripts

Place executable helpers in `scripts/`. Scripts are **sandboxed** — they cannot access the network or the host filesystem beyond `/tmp/sandbox/<skill>/`. Document each script in `SKILL.md`.

## 6. Examples

Place usage examples in `examples/`. Each example should be self-contained and runnable.

## 7. Tests

Place regression and benchmark tests in `tests/`. Tests must:
- Pass on a clean environment.
- Not require network access.
- Not require secrets.

## 8. Validation

```bash
vibe-skills inspect <category>/<name>
vibe-skills scan <category>/<name>
vibe-skills test <category>/<name>
```

A skill must pass scan + test before publication.

## 9. Publication

```bash
vibe-skills publish <category>/<name>
```

Publication requires:
- `security_status: scanned` (or `trusted`)
- `quality_score >= 60`
- All tests passing
- No unresolved conflicts

## 10. Versioning

Use semantic versioning:
- MAJOR: breaking change in skill contract
- MINOR: backward-compatible capability addition
- PATCH: fix or documentation improvement

Bump `universal_version` for any change. Bump `security_version` if scan outcome changes.
