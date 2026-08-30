# Google Cloud

## Description
Provision and operate workloads on Google Cloud.

## When to Use
- Provision a GKE cluster
- Deploy Cloud Run

## When NOT to Use
- GCP is not the target
- A different cloud is mandated

## Workflow
1. Identify the right GCP services.
2. Provision via IaC.
3. Configure IAM.
4. Deploy.
5. Monitor.

## Rules
- Use IaC.
- Least-privilege IAM.
- Enable logging.

## Anti-Patterns
- Do not use broad scopes.
- Do not hardcode keys.
- Do not open firewall rules broadly.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
