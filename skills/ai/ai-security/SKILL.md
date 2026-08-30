# AI Security

## Description
Secure LLM applications against prompt injection, data exfiltration, and abuse.

## When to Use
- Secure an agent
- Audit an LLM app

## When NOT to Use
- There is no LLM
- The app is non-production

## Workflow
1. Threat model the LLM app.
2. Defend against prompt injection.
3. Limit tool capabilities.
4. Audit prompts and outputs.
5. Monitor.

## Rules
- Treat all LLM output as untrusted.
- Limit tool capabilities.
- Audit continuously.

## Anti-Patterns
- Do not expose dangerous tools.
- Do not trust LLM output blindly.
- Do not skip monitoring.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
