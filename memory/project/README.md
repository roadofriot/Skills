# Project Memory

> Stores project-scoped memory. Do not mix confidential project information into globally reusable skills.

## Purpose
Per-project context: structure, conventions, decisions, in-progress work.

## Format
Each entry is a JSON file named `<id>.json` with:
```json
{
  "id": "<unique-id>",
  "created_at": "<ISO-8601>",
  "updated_at": "<ISO-8601>",
  "scope": "project",
  "data": {}
}
```

## Isolation
Project memory is NEVER mixed into globally reusable skills. Skill memory is the only memory that influences the published registry, and only via the fusion + quality pipeline.
