# NVIDIA NIM

## Description
Serve models with NVIDIA NIM containers.

## When to Use
- Serve a model with NIM
- Add a model to NIM

## When NOT to Use
- NIM is not available
- A different server is mandated

## Workflow
1. Pull the NIM image.
2. Configure the model.
3. Run the container.
4. Test the OpenAI-compatible API.
5. Monitor.

## Rules
- Use NIM for production serving.
- Use the OpenAI-compatible API.
- Monitor throughput.

## Anti-Patterns
- Do not expose the container without auth.
- Do not ignore resource limits.
- Do not skip monitoring.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
