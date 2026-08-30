# Agentic Coding

## Description
Use Claude for agentic coding with tool use and subagents.

## When to Use
- Build an agentic coder
- Add subagents to a coder

## When NOT to Use
- The task is a single LLM call
- No tools are available

## Workflow
1. Define the agent's goal.
2. Equip with tools.
3. Plan and execute in a loop.
4. Delegate to subagents.
5. Review and verify.

## Rules
- Equip agents with focused tools.
- Delegate broad searches to subagents.
- Verify outputs.

## Anti-Patterns
- Do not let agents run unbounded.
- Do not skip verification.
- Do not expose dangerous tools.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
