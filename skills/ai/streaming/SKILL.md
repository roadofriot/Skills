# Streaming Responses

## Description
Stream LLM outputs for low-latency UX.

## When to Use
- Stream chat responses
- Stream tool output

## When NOT to Use
- The model does not support streaming
- The UX does not benefit

## Workflow
1. Choose a streaming API.
2. Implement backpressure.
3. Handle errors mid-stream.
4. Test.

## Rules
- Handle backpressure.
- Handle mid-stream errors.
- Show progress to the user.

## Anti-Patterns
- Do not buffer everything.
- Do not ignore errors mid-stream.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
