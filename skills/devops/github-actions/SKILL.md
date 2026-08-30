# GitHub Actions

## Description
Automate CI/CD with GitHub Actions workflows.

## When to Use
- Build a CI workflow
- Add a deploy workflow

## When NOT to Use
- GitHub is not the platform
- A different CI is mandated

## Workflow
1. Define the workflow.
2. Choose runners.
3. Add steps and gates.
4. Use secrets securely.
5. Test.

## Rules
- Use action version pins.
- Use secrets for credentials.
- Cache dependencies.

## Anti-Patterns
- Do not use @main for actions.
- Do not print secrets.
- Do not skip tests in CI.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
