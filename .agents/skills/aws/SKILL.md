# AWS

## Description
Provision and operate workloads on AWS.

## When to Use
- Provision an EC2 instance
- Deploy a Lambda

## When NOT to Use
- AWS is not the target
- A different cloud is mandated

## Workflow
1. Identify the right AWS services.
2. Provision via IaC.
3. Configure security groups and IAM.
4. Deploy.
5. Monitor.

## Rules
- Use IaC.
- Least-privilege IAM.
- Enable logging.

## Anti-Patterns
- Do not use root credentials.
- Do not hardcode keys.
- Do not open security groups to 0.0.0.0/0.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
