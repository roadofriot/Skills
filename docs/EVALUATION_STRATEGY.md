# Evaluation Strategy

> 100-point quality system, benchmark framework, and A/B testing rules.

## 1. Quality Score

Every skill is scored on a 100-point scale across nine dimensions:

| Dimension | Points | What it Measures |
|-----------|--------|------------------|
| Correctness | 20 | Does the skill produce correct outputs? |
| Completeness | 15 | Does it cover the full capability surface? |
| Practicality | 15 | Is it usable in real projects? |
| Official Authority | 10 | Is it backed by an official source? |
| Recency | 10 | Is it up to date? |
| Security | 10 | Does it pass the security pipeline? |
| Test Coverage | 10 | Are tests present and passing? |
| Documentation | 5 | Is documentation clear and complete? |
| Compatibility | 5 | Does it work across supported models? |
| **Total** | **100** | |

## 2. Grades

| Score | Grade | Action |
|-------|-------|--------|
| 95-100 | S+ | Promote; recommend as default |
| 90-94 | S | Promote |
| 80-89 | A | Publish |
| 70-79 | B | Publish with notes |
| 60-69 | C | Staging only |
| <60 | — | Quarantine |

Scores are **never** permanently hardcoded. Every score has a timestamp and is recalculated on update.

## 3. Score History

Each score is appended to `metadata.json`'s `provenance.benchmark_history`. Historical scores are queryable for trend analysis.

## 4. Benchmark Datasets

Benchmark datasets live in `benchmarks/<category>/`:

| Category | Datasets |
|----------|----------|
| Frontend | React component, Next.js page, responsive layout, accessibility |
| Backend | REST API, GraphQL resolver, auth middleware, error handling |
| Database | Schema design, migration, query optimization, indexing |
| DevOps | Dockerfile, Kubernetes manifest, Terraform module, CI/CD pipeline |
| AI | RAG pipeline, tool calling, agent loop, prompt engineering |
| Mobile | Flutter screen, React Native navigation, Expo config |
| Security | Secret scan, dependency audit, input validation, sandbox escape test |
| Debugging | Stack trace analysis, regression bisection, memory leak |
| Refactoring | Extract function, rename across files, dead code removal |
| Architecture | System design, service boundaries, data flow |
| Testing | Unit test authoring, integration test, e2e test, mock setup |
| Documentation | API reference, README, inline docs |

Every major skill has at least one benchmark task.

## 5. Benchmark Metrics

| Metric | Definition |
|--------|------------|
| Task Success Rate | % of benchmark tasks completed successfully |
| Code Correctness | % of generated code that passes tests |
| Test Pass Rate | % of test suites that pass |
| Regression Rate | % of previously-passing tasks that now fail |
| Security Violations | Count of security policy violations |
| Tool Success Rate | % of tool calls that succeed |
| Token Usage | Total tokens consumed |
| Latency | Wall-clock time per task |
| Human Approval | % of outputs approved by human review |
| Hallucination Rate | % of outputs containing fabricated facts |

## 6. A/B Testing

Provider skills are compared against fused Universal Skills:

```
Claude debugging    ──┐
Codex debugging     ──┤──> Universal debugging  ──> benchmark
Gemini debugging    ──┤
Community debugging ──┘
```

A fused skill is only **promoted** if it:
1. Outperforms or matches every provider skill on benchmark metrics, OR
2. Provides measurable additional value (broader coverage, better compatibility) without regression.

A/B test results are stored in `benchmarks/results/<skill>-<timestamp>.json`.

## 7. Regression Testing

Whenever a skill changes (new version, new fusion, new security scan):

```
New Skill Version
       |
       v
Existing Benchmark
       |
       v
Regression Detection
       |
       +---- fail ---> reject
       |
       +---- pass ---> publish
```

A regression **never** auto-publishes. The previous version remains active until the new version passes all regression tests.

## 8. Confidence Score

In addition to the quality score, every skill carries a `confidence_score` (0-100) reflecting how much evidence backs the quality score:
- High confidence: many benchmark runs, multiple sources, recent verification.
- Low confidence: few benchmark runs, single source, stale verification.

The Skill Router prefers high-confidence skills when quality scores are close.

## 9. Evaluation Cadence

| Trigger | Action |
|---------|--------|
| New skill imported | Run full benchmark suite |
| Skill updated upstream | Run regression suite |
| Fusion produced | Run A/B test against sources |
| Security scan change | Re-run benchmarks |
| Scheduled (weekly) | Re-run full suite on all published skills |

## 10. Benchmark Authoring

Benchmarks are authored as Markdown task specs in `benchmarks/<category>/<name>.md`:

```markdown
# <Benchmark Name>

## Task
<what the skill must accomplish>

## Inputs
<inputs provided>

## Expected Output
<expected output>

## Scoring
<how the output is scored>

## Timeout
<max wall-clock time>
```

See [`docs/BENCHMARKING.md`](BENCHMARKING.md) for the full authoring guide.
