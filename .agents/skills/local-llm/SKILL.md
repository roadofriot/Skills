# Local LLM

## Description
Run and serve LLMs locally with Ollama, llama.cpp, or vLLM.

## When to Use
- Serve a local model
- Set up Ollama

## When NOT to Use
- Hardware is too limited
- Cloud is required

## Workflow
1. Choose a runtime (Ollama, llama.cpp, vLLM).
2. Pick a model that fits hardware.
3. Serve locally.
4. Benchmark.
5. Integrate.

## Rules
- Match model size to hardware.
- Quantize where needed.
- Benchmark locally.

## Anti-Patterns
- Do not run models too large for hardware.
- Do not assume cloud latency.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
