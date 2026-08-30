# Retrieval-Augmented Generation

## Description
Build RAG pipelines with chunking, embedding, retrieval, and citation.

## When to Use
- Build a docs RAG
- Build a code RAG

## When NOT to Use
- The corpus is tiny
- The task does not need retrieval

## Workflow
1. Choose chunking strategy.
2. Embed and index.
3. Retrieve relevant chunks.
4. Generate with citations.
5. Evaluate.

## Rules
- Chunk at semantic boundaries.
- Cite sources.
- Evaluate retrieval quality.

## Anti-Patterns
- Do not retrieve too much.
- Do not skip citations.
- Do not ignore retrieval quality.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
