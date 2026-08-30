# TensorRT

## Description
Optimize inference with TensorRT engines.

## When to Use
- Build a TensorRT engine
- Optimize inference

## When NOT to Use
- TensorRT is not available
- The model is not supported

## Workflow
1. Convert the model to ONNX.
2. Build a TensorRT engine.
3. Choose precision (FP32/FP16/INT8).
4. Benchmark.
5. Deploy.

## Rules
- Choose the right precision.
- Use dynamic shapes where needed.
- Benchmark end-to-end.

## Anti-Patterns
- Do not ignore calibration for INT8.
- Do not assume speedups without measurement.
- Do not ignore version compatibility.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
