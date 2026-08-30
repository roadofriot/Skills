# Gemini Multimodal

## Description
Build multimodal applications with Gemini (image, audio, video).

## When to Use
- Build a Gemini multimodal app
- Process images with Gemini

## When NOT to Use
- No multimodal model is available
- The task is text-only

## Workflow
1. Identify modalities.
2. Preprocess inputs.
3. Call Gemini with multimodal content.
4. Parse outputs.
5. Test.

## Rules
- Preprocess each modality correctly.
- Handle missing modalities.
- Test edge cases.

## Anti-Patterns
- Do not assume all inputs are present.
- Do not ignore size limits.
- Do not skip validation.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
