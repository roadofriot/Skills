# AI Guardrails

## Description
Add input and output guardrails to LLM applications.

## When to Use
- Add PII redaction
- Add jailbreak defense

## When NOT to Use
- The task has no risk surface
- The model is local-only

## Workflow
1. Identify risks (PII, jailbreaks, toxicity).
2. Add input guardrails.
3. Add output guardrails.
4. Test adversarially.
5. Iterate.

## Rules
- Defense in depth.
- Test adversarially.
- Log guardrail triggers.

## Anti-Patterns
- Do not rely on one layer.
- Do not silently drop outputs without logging.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
