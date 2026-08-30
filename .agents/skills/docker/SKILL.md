# Docker

## Description
Build, optimize, and run containers with Docker and Compose.

## When to Use
- Containerize an app
- Optimize a Dockerfile

## When NOT to Use
- There is no application to containerize
- The app is already containerized

## Workflow
1. Write a minimal Dockerfile.
2. Optimize layer caching.
3. Use multi-stage builds.
4. Pin base image versions.
5. Run as a non-root user.

## Rules
- Pin base image versions.
- Use multi-stage builds.
- Run as non-root.

## Anti-Patterns
- Do not bake secrets into images.
- Do not run as root.
- Do not use :latest tags.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
