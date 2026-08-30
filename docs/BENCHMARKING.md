# Benchmarking

> Benchmark authoring, execution, and A/B testing.

## 1. Benchmark Layout

Benchmarks live in `benchmarks/<category>/<name>.md`:

```
benchmarks/
├── frontend/
├── backend/
├── database/
├── devops/
├── ai/
├── mobile/
├── security/
├── debugging/
├── refactoring/
├── architecture/
├── testing/
└── documentation/
```

## 2. Benchmark Spec Format

```markdown
# <Benchmark Name>

## Task
<what the skill must accomplish>

## Inputs
<inputs provided>

## Expected Output
<expected output>

## Scoring
<how the output is scored; map to metrics>

## Timeout
<max wall-clock seconds>

## Tags
<tags for filtering>
```

## 3. Metrics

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

## 4. Running Benchmarks

```bash
vibe-skills benchmark <skill>
vibe-skills benchmark <skill> --suite <category>
vibe-skills benchmark <skill> --compare <other-skill>
```

Results are stored in `benchmarks/results/<skill>-<timestamp>.json`.

## 5. A/B Testing

Compare provider skills against the fused Universal Skill:

```bash
vibe-skills fuse debugging
vibe-skills benchmark debugging --compare-sources
```

Output:

```
Skill                   | Success | Correctness | Tokens | Latency
------------------------|---------|-------------|--------|--------
anthropic/debugging     | 92%     | 88%         | 4.2k   | 12.1s
openai/debugging        | 90%     | 85%         | 3.8k   | 10.4s
google/debugging        | 88%     | 84%         | 4.5k   | 13.2s
community/debugging     | 85%     | 80%         | 3.2k   | 9.1s
universal/debugging     | 94%     | 91%         | 4.0k   | 11.5s   <-- promoted
```

Promotion rules:
1. Universal skill must outperform or match every source, OR
2. Provide measurable additional value without regression.

## 6. Regression Testing

On any skill change:

```bash
vibe-skills test <skill> --regression
```

A regression never auto-publishes. The previous version remains active.

## 7. Scheduled Evaluation

Run weekly:

```bash
vibe-skills benchmark --all --suite full
```

Recalculates quality + confidence scores for all published skills.

## 8. Authoring Guidelines

- Each benchmark must be self-contained (no network, no secrets).
- Each benchmark must have a deterministic expected output where possible.
- For non-deterministic tasks, use rubric-based scoring with multiple evaluators.
- Tag benchmarks with the skills they target.
- Keep benchmarks short — target < 60 seconds per task.

## 9. Result Schema

```json
{
  "skill": "core.debugging",
  "version": "1.2.0",
  "benchmark": "debugging/stack-trace-analysis",
  "timestamp": "<ISO-8601>",
  "metrics": {
    "task_success_rate": 1.0,
    "code_correctness": 0.94,
    "test_pass_rate": 1.0,
    "token_usage": 3850,
    "latency_seconds": 11.5
  },
  "regression": false,
  "notes": ""
}
```
