# Requirement Analysis

## Description
Translate a user request into a structured TaskSpec with goals, constraints, deliverables, and acceptance criteria.

## When to Use
- Build a Flutter SaaS app
- Refactor the auth module
- Write a Terraform module

## When NOT to Use
- The request is purely conversational
- The request is already a complete TaskSpec

## Workflow
1. Parse the user request into intent and constraints.
2. Identify deliverable type (code, doc, config, test).
3. Identify required capabilities and frameworks.
4. Define acceptance criteria.
5. Produce a TaskSpec object.

## Rules
- Separate facts from inferences from recommendations.
- Surface assumptions explicitly.
- Prefer the safest production-grade default when a decision is required.

## Anti-Patterns
- Do not invent requirements the user did not state.
- Do not collapse distinct concerns into one task.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
