# Skill Memory

> Stores skill-scoped memory. Do not mix confidential project information into globally reusable skills.

## Purpose
Skill-scoped state: last fusion, last benchmark, last security scan.

## Format
Each entry is a JSON file named `<id>.json` with:
```json
{
  "id": "<unique-id>",
  "created_at": "<ISO-8601>",
  "updated_at": "<ISO-8601>",
  "scope": "skill",
  "data": {}
}
```

## Isolation
Skill memory is NEVER mixed into globally reusable skills. Skill memory is the only memory that influences the published registry, and only via the fusion + quality pipeline.
