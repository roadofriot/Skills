# Task Memory

> Stores task-scoped memory. Do not mix confidential project information into globally reusable skills.

## Purpose
Per-task context: inputs, intermediate results, current step.

## Format
Each entry is a JSON file named `<id>.json` with:
```json
{
  "id": "<unique-id>",
  "created_at": "<ISO-8601>",
  "updated_at": "<ISO-8601>",
  "scope": "task",
  "data": {}
}
```

## Isolation
Task memory is NEVER mixed into globally reusable skills. Skill memory is the only memory that influences the published registry, and only via the fusion + quality pipeline.
