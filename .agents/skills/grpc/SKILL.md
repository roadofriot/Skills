# gRPC

## Description
Build gRPC services with Protocol Buffers.

## When to Use
- Build a gRPC service
- Define a proto

## When NOT to Use
- REST is mandated
- No inter-service RPC is needed

## Workflow
1. Define the proto.
2. Generate stubs.
3. Implement the service.
4. Handle errors.
5. Test.

## Rules
- Define protos first.
- Use streaming where appropriate.
- Handle errors with status codes.

## Anti-Patterns
- Do not skip backward compatibility.
- Do not ignore deadlines.
- Do not return unstructured errors.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
