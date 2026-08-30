# CUDA

## Description
Write and optimize CUDA kernels for NVIDIA GPUs.

## When to Use
- Write a CUDA kernel
- Optimize a kernel

## When NOT to Use
- No NVIDIA GPU is available
- The workload is not parallelizable

## Workflow
1. Identify the parallelizable workload.
2. Write the kernel.
3. Manage memory transfers.
4. Optimize occupancy.
5. Profile with Nsight.

## Rules
- Minimize host-device transfers.
- Use shared memory.
- Profile before optimizing.

## Anti-Patterns
- Do not ignore memory coalescing.
- Do not premature optimize.
- Do not ignore error codes.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
