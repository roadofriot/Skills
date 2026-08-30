# Deployment

## Description
Deploy applications to cloud, container, or serverless platforms safely.

## When to Use
- Deploy to Kubernetes
- Deploy to Vercel

## When NOT to Use
- There is nothing to deploy
- The system is not ready

## Workflow
1. Choose a deployment target.
2. Define a deployment strategy (blue/green, canary).
3. Automate the deployment.
4. Plan rollback.
5. Monitor post-deploy.

## Rules
- Automate deployments.
- Always have a rollback plan.
- Monitor after deploy.

## Anti-Patterns
- Do not deploy without tests.
- Do not deploy without rollback.
- Do not deploy on Fridays without coverage.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
