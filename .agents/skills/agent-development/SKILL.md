# Agent Development

## Description
Build LLM agents with planning, memory, and tool use.

## When to Use
- Build a research agent
- Build a coding agent

## When NOT to Use
- The task is a single LLM call
- There are no tools

## Workflow
1. Define the agent's goal.
2. Choose a loop (ReAct, plan-execute).
3. Add tools and memory.
4. Add guardrails.
5. Test the agent.

## Rules
- Keep the loop explicit.
- Add guardrails.
- Test thoroughly.

## Anti-Patterns
- Do not let agents run unbounded.
- Do not skip guardrails.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
