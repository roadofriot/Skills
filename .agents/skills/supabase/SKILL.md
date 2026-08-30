# Supabase

## Description
Build with Supabase: Postgres, Auth, Storage, Realtime, Edge Functions.

## When to Use
- Build a Supabase app
- Add Supabase Auth

## When NOT to Use
- Supabase is not chosen
- A different backend is mandated

## Workflow
1. Model the schema in Postgres.
2. Enable Auth.
3. Configure RLS policies.
4. Add Storage where needed.
5. Use Edge Functions for server-side logic.

## Rules
- Use RLS for security.
- Use the Postgres underneath.
- Keep Edge Functions small.

## Anti-Patterns
- Do not bypass RLS.
- Do not store secrets in Edge Functions.
- Do not ignore RLS policies.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
