# Inference Optimization

## Description
Optimize AI inference for latency and throughput.

## When to Use
- Optimize LLM inference
- Reduce inference latency

## When NOT to Use
- No model is deployed
- Latency is not a concern

## Workflow
1. Profile the pipeline.
2. Optimize the model (quantization, pruning, distillation).
3. Optimize the server (batching, paged attention).
4. Benchmark.
5. Deploy.

## Rules
- Profile the whole pipeline.
- Optimize model and server.
- Measure end-to-end.

## Anti-Patterns
- Do not optimize one stage in isolation.
- Do not trade accuracy blindly.
- Do not skip measurement.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
