# Inference Optimization

## Description
Optimize LLM inference for latency, throughput, and cost.

## When to Use
- Serve a model with vLLM
- Quantize a model

## When NOT to Use
- The model is small
- Latency is not a concern

## Workflow
1. Profile inference.
2. Choose serving framework (vLLM, TensorRT-LLM, etc.).
3. Apply quantization/speculative decoding where appropriate.
4. Benchmark.
5. Deploy.

## Rules
- Profile before optimizing.
- Choose the right serving stack.
- Measure latency and throughput.

## Anti-Patterns
- Do not optimize without measurement.
- Do not trade correctness for speed carelessly.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
