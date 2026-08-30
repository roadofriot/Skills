# Model Routing

## Description
Route tasks across multiple models based on capability and cost.

## When to Use
- Route coding to Claude
- Route vision to Gemini

## When NOT to Use
- Only one model is configured
- The task is not LLM-based

## Workflow
1. Detect required capabilities.
2. Rank configured models.
3. Select primary and fallback.
4. Route.

## Rules
- Keep routing configurable.
- Decouple routing from skills.
- Provide fallback.

## Anti-Patterns
- Do not hardcode one model.
- Do not ignore cost ceilings.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
