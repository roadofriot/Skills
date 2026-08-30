# CI/CD

## Description
Design and implement continuous integration and delivery pipelines.

## When to Use
- Build a GitHub Actions pipeline
- Set up deployment automation

## When NOT to Use
- There is no codebase
- The project is not deployed

## Workflow
1. Identify build, test, and deploy stages.
2. Choose a CI/CD platform.
3. Implement the pipeline as code.
4. Add gates (tests, security, reviews).
5. Automate deployment.

## Rules
- Pipeline as code.
- Fast feedback first.
- Never deploy untested code.

## Anti-Patterns
- Do not store secrets in pipeline files.
- Do not skip gates.
- Do not deploy manually if automation exists.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
