# Project Discovery

## Description
Inspect an existing codebase to identify language, framework, package manager, build system, architecture, AI integrations, skill systems, configuration, tests, and documentation.

## When to Use
- Inspect the project
- Onboard to an unfamiliar repo
- Generate a project summary

## When NOT to Use
- The project is empty or brand new
- The project is a library with no entry point

## Workflow
1. Read README, package manifest, and config files.
2. Detect language and framework from file extensions and manifests.
3. Identify package manager and build system.
4. Map the directory structure and entry points.
5. Detect existing AI integrations and skill systems.
6. Produce a structured ProjectSpec.

## Rules
- Never delete working functionality during discovery.
- Reuse existing infrastructure wherever possible.
- Maintain backward compatibility.
- Document assumptions explicitly.

## Anti-Patterns
- Do not propose destructive changes without justification.
- Do not assume a single language or framework.
- Do not skip tests and configuration files.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
