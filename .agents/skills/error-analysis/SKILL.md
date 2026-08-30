# Error Analysis

## Description
Analyze errors, stack traces, and logs to identify root causes.

## When to Use
- Analyze a crash
- Diagnose a 500 error

## When NOT to Use
- There is no error
- The error is not reproducible

## Workflow
1. Capture the full error and stack trace.
2. Reproduce if possible.
3. Identify the failing component.
4. Trace inputs and state.
5. Form a root-cause hypothesis.

## Rules
- Capture the full stack trace.
- Reproduce before theorizing.
- Trace inputs and state.

## Anti-Patterns
- Do not jump to conclusions.
- Do not fix symptoms.
- Do not ignore correlated logs.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
