# CUDA-X

## Description
Use NVIDIA CUDA-X libraries (cuBLAS, cuDNN, cuFFT, etc.).

## When to Use
- Use cuDNN for convolutions
- Use cuBLAS for GEMM

## When NOT to Use
- No NVIDIA GPU is available
- The library is not needed

## Workflow
1. Identify the right library.
2. Use the optimized API.
3. Benchmark against a naive implementation.
4. Tune.

## Rules
- Use optimized libraries.
- Benchmark against naive.
- Tune parameters.

## Anti-Patterns
- Do not reimplement what libraries provide.
- Do not ignore versions.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
