# AI Evaluation

## Description
Evaluate LLM outputs with metrics, rubrics, and human review.

## When to Use
- Eval a RAG pipeline
- Eval a coding agent

## When NOT to Use
- There is no model
- The task is non-AI

## Workflow
1. Define eval criteria.
2. Choose metrics (automated + human).
3. Run eval on a held-out set.
4. Analyze results.
5. Iterate.

## Rules
- Use real held-out data.
- Combine automated and human eval.
- Track metrics over time.

## Anti-Patterns
- Do not eval on training data.
- Do not rely on one metric.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
