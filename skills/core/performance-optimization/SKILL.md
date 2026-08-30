# Performance Optimization

## Description
Profile, identify bottlenecks, and optimize code and systems for latency and throughput.

## When to Use
- Optimize a slow query
- Reduce API latency

## When NOT to Use
- There is no measured problem
- The code is throwaway

## Workflow
1. Establish a baseline measurement.
2. Profile to find the real bottleneck.
3. Apply the minimal effective optimization.
4. Re-measure.
5. Document the trade-off.

## Rules
- Measure before optimizing.
- Optimize the real bottleneck.
- Prefer algorithmic over micro-optimizations.

## Anti-Patterns
- Do not optimize without a baseline.
- Do not micro-optimize prematurely.
- Do not trade correctness for speed.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
