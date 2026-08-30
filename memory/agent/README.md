# Agent Memory

> Stores agent-scoped memory. Do not mix confidential project information into globally reusable skills.

## Purpose
Per-agent state: agent role, prior actions, pending delegations.

## Format
Each entry is a JSON file named `<id>.json` with:
```json
{
  "id": "<unique-id>",
  "created_at": "<ISO-8601>",
  "updated_at": "<ISO-8601>",
  "scope": "agent",
  "data": {}
}
```

## Isolation
Agent memory is NEVER mixed into globally reusable skills. Skill memory is the only memory that influences the published registry, and only via the fusion + quality pipeline.
