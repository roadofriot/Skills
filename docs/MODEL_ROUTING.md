# Model Routing

> How the Model Router selects and ranks models for a task.

## 1. Independence

Model selection is **independent** of skill selection. The Skill Router picks capabilities; the Model Router picks the executor. This separation keeps skills portable across vendors.

## 2. Pipeline

```
Task
 |
 v
Capability Detection
 |
 v
Model Ranking
 |
 +-- Claude
 +-- Codex
 +-- Gemini
 +-- NVIDIA models
 +-- local models
 +-- other configured models
```

## 3. Ranking Dimensions

| Dimension | Weight (default) | Description |
|-----------|------------------|-------------|
| coding quality | 20 | Code correctness on benchmarks |
| reasoning | 15 | Multi-step reasoning ability |
| context | 10 | Effective context window |
| latency | 10 | Wall-clock response time |
| cost | 10 | Per-token cost |
| availability | 10 | Uptime / rate limits |
| tool support | 10 | Native tool calling |
| vision | 5 | Multimodal image input |
| structured output | 5 | JSON / schema enforcement |
| local/offline | 5 | Runs without network |

Weights are configurable in `config/models.yaml`. **No model is permanently best.**

## 4. Configuration

`config/models.yaml`:

```yaml
models:
  - id: claude-sonnet-4
    provider: anthropic
    capabilities: [coding, reasoning, tool-calling, vision, structured-output]
    context_window: 200000
    weights:
      coding_quality: 20
      reasoning: 15
      # ...
    enabled: true

  - id: gpt-5-codex
    provider: openai
    capabilities: [coding, reasoning, tool-calling, structured-output]
    context_window: 128000
    enabled: true

  - id: gemini-2.5-pro
    provider: google
    capabilities: [coding, reasoning, tool-calling, vision, structured-output]
    context_window: 1000000
    enabled: true

  - id: local-llama-3.3-70b
    provider: ollama
    capabilities: [coding, reasoning]
    context_window: 32000
    weights:
      local_offline: 5
    enabled: true
```

## 5. Capability Detection

Given a `TaskSpec`, the Model Router determines required capabilities:
- Coding task → requires `coding`.
- Multimodal input → requires `vision`.
- Structured JSON output → requires `structured-output`.
- Offline constraint → requires `local_offline`.

Models lacking a required capability are filtered out before ranking.

## 6. Output

The Model Router returns an ordered list:

```json
{
  "ranked_models": [
    {"id": "claude-sonnet-4", "score": 92, "reason": "best coding + tool calling"},
    {"id": "gpt-5-codex", "score": 88, "reason": "strong coding, no vision"},
    {"id": "gemini-2.5-pro", "score": 85, "reason": "huge context, higher latency"}
  ],
  "fallback": "local-llama-3.3-70b"
}
```

## 7. Fallback

If no configured model meets the task requirements, the router falls back to the highest-scoring local model. If no local model is available, the task is rejected with a clear reason.

## 8. Cost Awareness

The router respects a configurable cost ceiling. If the top-ranked model exceeds the ceiling, the router downgrades to the next-ranked model within budget.

## 9. Streaming

For long-running tasks, the router prefers models with streaming support. Streaming is a tiebreaker, not a hard filter.

## 10. A/B Model Testing

Operators can run the same task across multiple models and compare results:

```bash
vibe-skills benchmark <skill> --compare-models claude-sonnet-4,gpt-5-codex,gemini-2.5-pro
```

Results feed back into `weights` tuning.
