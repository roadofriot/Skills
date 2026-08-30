# Fine-Tuning

## Description
Fine-tune models on domain data with proper evaluation.

## When to Use
- Fine-tune for a domain
- Fine-tune for style

## When NOT to Use
- The task does not need fine-tuning
- RAG suffices

## Workflow
1. Prepare the dataset.
2. Choose a base model.
3. Fine-tune with held-out eval.
4. Evaluate against the base.
5. Deploy or rollback.

## Rules
- Hold out a real eval set.
- Compare against the base model.
- Watch for catastrophic forgetting.

## Anti-Patterns
- Do not fine-tune without an eval set.
- Do not skip base comparison.
- Do not overfit.

## Examples
See `examples/`.

## References
See `references/`.

## Conflicts
None.
