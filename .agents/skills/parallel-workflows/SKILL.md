# Claude Parallel Workflows

## Description
Run parallel Claude workflows for speed and breadth.

## When to Use
- Run parallel research
- Parallelize a refactor

## When NOT to Use
- The work is sequential
- Parallelism is not available

## Workflow
1. Identify parallelizable work.
2. Spawn parallel agents.
3. Merge results.
4. Resolve conflicts.
5. Verify.

## Rules
- Identify truly independent work.
- Merge carefully.
- Verify merged results.

## Anti-Patterns
- Do not parallelize dependent work.
- Do not ignore merge conflicts.
- Do not spawn unbounded parallelism.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
