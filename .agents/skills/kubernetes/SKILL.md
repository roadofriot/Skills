# Kubernetes

## Description
Deploy and operate workloads on Kubernetes.

## When to Use
- Deploy to Kubernetes
- Write a Helm chart

## When NOT to Use
- Kubernetes is overkill
- A simpler platform suffices

## Workflow
1. Write manifests or Helm charts.
2. Configure resources and probes.
3. Set up RBAC.
4. Deploy.
5. Monitor.

## Rules
- Declare resources and probes.
- Use namespaces.
- Use Helm for templating.

## Anti-Patterns
- Do not run as root.
- Do not skip probes.
- Do not ignore resource limits.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
