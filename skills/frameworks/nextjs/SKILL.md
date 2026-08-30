# Next.js

## Description
Build Next.js applications with App Router, SSR, SSG, and API routes.

## When to Use
- Build a Next.js app
- Add an API route

## When NOT to Use
- The project is not Next.js
- SPA is sufficient

## Workflow
1. Choose rendering strategy per page.
2. Implement with App Router.
3. Add API routes where needed.
4. Optimize data fetching.
5. Deploy.

## Rules
- Choose the right rendering strategy per page.
- Use Server Components by default.
- Minimize client JS.

## Anti-Patterns
- Do not ship secrets to the client.
- Do not ignore data fetching patterns.
- Do not bypass the App Router.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
