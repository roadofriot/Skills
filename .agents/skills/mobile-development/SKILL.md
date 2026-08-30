# Mobile Development

## Description
Implement mobile apps with Flutter, React Native, or Expo.

## When to Use
- Build a Flutter app
- Set up Expo navigation

## When NOT to Use
- There is no mobile target
- The mobile app already works

## Workflow
1. Set up the project structure.
2. Implement screens following the UI spec.
3. Wire navigation and state.
4. Add platform-specific handling where needed.
5. Verify build on iOS and Android targets.

## Rules
- Keep platform-specific code isolated.
- Handle offline state.
- Test on real devices.

## Anti-Patterns
- Do not block the UI thread.
- Do not hardcode dimensions.
- Do not ignore platform conventions.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
