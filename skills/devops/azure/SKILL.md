# Azure

## Description
Provision and operate workloads on Azure.

## When to Use
- Provision an AKS cluster
- Deploy Azure Functions

## When NOT to Use
- Azure is not the target
- A different cloud is mandated

## Workflow
1. Identify the right Azure services.
2. Provision via IaC.
3. Configure RBAC.
4. Deploy.
5. Monitor.

## Rules
- Use IaC.
- Least-privilege RBAC.
- Enable logging.

## Anti-Patterns
- Do not use admin credentials.
- Do not hardcode secrets.
- Do not open NSGs broadly.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
