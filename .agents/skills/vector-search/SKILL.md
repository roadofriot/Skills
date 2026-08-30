# Vector Search

## Description
Build and tune vector search indexes for fast similarity retrieval.

## When to Use
- Build a vector index
- Tune retrieval

## When NOT to Use
- There are no vectors
- The corpus is tiny

## Workflow
1. Choose a vector store.
2. Index embeddings.
3. Tune retrieval (k, filters, reranking).
4. Evaluate.

## Rules
- Tune k and filters.
- Use reranking where helpful.
- Measure recall.

## Anti-Patterns
- Do not ignore filters.
- Do not skip reranking when quality matters.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
