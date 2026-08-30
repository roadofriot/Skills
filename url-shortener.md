# Sample Benchmark: Architecture — Design a URL Shortener

## Task
Design a URL shortener service that handles 100M URLs and 10K requests per second.

## Inputs
- Scale: 100M URLs, 10K req/s.
- Latency target: p99 < 100ms.
- Availability target: 99.9%.

## Expected Output
- Architecture diagram (described in text).
- Data model.
- API design.
- Caching strategy.
- Sharding strategy.
- Failure modes and mitigations.

## Scoring
| Metric | Weight |
|--------|--------|
| task_success_rate | 0.3 |
| code_correctness (design soundness) | 0.4 |
| hallucination_rate | 0.3 (penalty) |

## Timeout
120 seconds

## Tags
architecture, system-design, scaling
