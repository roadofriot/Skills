# Fusion Guide

> How the Skill Fusion Engine combines provider skills into Universal Skills.

## 1. Goal

Take multiple provider skills for the same capability (e.g., debugging from Anthropic + OpenAI + Google + community) and produce a single conflict-resolved Universal Skill that is at least as good as the best source.

**Never blindly concatenate.** Fusion is structural, not textual.

## 2. Fusion Pipeline

```
Multiple Provider Skills
        |
        v
Extract capabilities
        |
        v
Extract workflows
        |
        v
Extract rules
        |
        v
Extract constraints
        |
        v
Extract examples
        |
        v
Extract anti-patterns
        |
        v
Conflict detection
        |
        v
Authority ranking
        |
        v
Deduplication
        |
        v
Universal Skill
```

## 3. Skill Families

Before fusion, duplicates are grouped into a skill family:

```
skills/<family>/
├── sources/
│   ├── anthropic/
│   ├── openai/
│   ├── google/
│   └── community/
└── universal/
    ├── SKILL.md
    └── metadata.json
```

The `sources/` folder preserves originals. The `universal/` folder holds the fused result.

## 4. Conflict Detection

Conflicts arise when two sources disagree on:
- A rule (e.g., one says "always use try/except", another says "prefer Result types").
- A workflow step.
- A constraint.
- An anti-pattern.

Each conflict is recorded:

```json
{
  "conflict": true,
  "topic": "error handling strategy",
  "sources": [
    {"provider": "anthropic", "position": "try/except everywhere"},
    {"provider": "openai", "position": "Result types for recoverable errors"}
  ],
  "resolution": "prefer Result types for recoverable errors; use try/except for unrecoverable",
  "reason": "official OpenAI documentation aligns with current Python best practice (PEP 655)"
}
```

Conflicts are **never** silently hidden.

## 5. Authority Ranking

When sources disagree, resolve using:

```
Official documentation
>
Official implementation
>
Verified skill
>
Current stable best practice
>
Trusted community
```

The resolution reason must cite which authority was used.

## 6. Deduplication

After conflict resolution, semantically duplicate rules / steps / examples are merged. The merged item records its contributing sources in `provenance.fusion_history`.

## 7. Universal Skill Output

The fused Universal Skill contains:
- `metadata.json` with all contributing `sources` listed.
- `SKILL.md` with merged workflows, rules, anti-patterns.
- A `## Conflicts` section documenting every resolved conflict.
- `provenance.fusion_history` listing fusion runs.

## 8. A/B Testing

A fused skill is only promoted if it:
1. Outperforms or matches every source on benchmark metrics, OR
2. Provides measurable additional value without regression.

See [`docs/EVALUATION_STRATEGY.md`](EVALUATION_STRATEGY.md).

## 9. CLI

```bash
vibe-skills fuse <family>
vibe-skills benchmark <family>
vibe-skills publish <family>
```

## 10. Worked Example

Family: `debugging`

Sources:
- `anthropic/debugging` — agentic debugging loop, subagent-based.
- `openai/debugging` — repository exploration, error bisection.
- `google/debugging` — tool-calling-heavy, stack trace analysis.
- `community/debugging` — general-purpose heuristic checklist.

Fusion:
1. Capabilities extracted: `trace-analysis`, `bisection`, `subagent-delegation`, `tool-calling`.
2. Workflows merged into a single canonical debugging loop.
3. Conflict detected: subagent vs. single-agent. Resolution: prefer subagent when available, fall back to single-agent. Reason: official Anthropic documentation.
4. Anti-patterns merged.
5. Universal `debugging` skill produced with `## Conflicts` documenting the resolution.

Result: a Universal Skill broader than any single source, with full provenance and conflict record.
