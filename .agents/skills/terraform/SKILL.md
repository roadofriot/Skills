# Terraform

## Description
Provision infrastructure as code with Terraform.

## When to Use
- Provision infra with Terraform
- Write a Terraform module

## When NOT to Use
- IaC is not needed
- A different IaC tool is mandated

## Workflow
1. Organize into modules.
2. Use a remote state backend.
3. Plan before apply.
4. Lock state.
5. Review plans.

## Rules
- Use modules.
- Use remote state.
- Review plans.

## Anti-Patterns
- Do not commit state.
- Do not apply without plan review.
- Do not hardcode secrets.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
