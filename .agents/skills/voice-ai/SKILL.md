# Voice AI

## Description
Build speech-to-text and text-to-speech applications.

## When to Use
- Build a transcription app
- Build a voice assistant

## When NOT to Use
- The task has no audio
- No STT/TTS is available

## Workflow
1. Choose STT/TTS providers.
2. Implement streaming where needed.
3. Handle latency.
4. Test.

## Rules
- Choose the right provider.
- Stream for low latency.
- Handle errors gracefully.

## Anti-Patterns
- Do not ignore latency.
- Do not store audio without consent.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
