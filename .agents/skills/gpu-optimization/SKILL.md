# GPU Optimization

## Description
Optimize workloads for NVIDIA GPUs.

## When to Use
- Optimize a GPU workload
- Profile a kernel

## When NOT to Use
- No GPU is available
- The workload is not GPU-bound

## Workflow
1. Profile with Nsight.
2. Identify bottlenecks.
3. Optimize memory, compute, or occupancy.
4. Re-measure.
5. Document.

## Rules
- Profile before optimizing.
- Optimize the real bottleneck.
- Measure.

## Anti-Patterns
- Do not optimize without profiling.
- Do not trade correctness for speed carelessly.
- Do not ignore memory transfers.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
