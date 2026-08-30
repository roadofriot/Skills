# TensorRT-LLM

## Description
Optimize LLM inference with TensorRT-LLM.

## When to Use
- Serve an LLM with TensorRT-LLM
- Optimize LLM inference

## When NOT to Use
- TensorRT-LLM is not available
- The model is not supported

## Workflow
1. Convert the model.
2. Build the engine.
3. Tune batching and paged attention.
4. Benchmark.
5. Deploy.

## Rules
- Use paged attention.
- Tune batching.
- Benchmark latency and throughput.

## Anti-Patterns
- Do not ignore memory planning.
- Do not assume speedups without measurement.
- Do not ignore version compatibility.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
