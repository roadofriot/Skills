# Model Selection

## Description
Choose the right model for a task based on capability, cost, latency, and constraints.

## When to Use
- Pick a coding model
- Pick a vision model

## When NOT to Use
- There is only one configured model
- The task does not need an LLM

## Workflow
1. Identify required capabilities.
2. Filter models by capability.
3. Rank by quality, cost, latency.
4. Select the best fit.
5. Provide fallback.

## Rules
- Match capability to task.
- Consider cost and latency.
- Always have a fallback.

## Anti-Patterns
- Do not default to one model.
- Do not ignore cost.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
