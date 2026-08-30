# Provider Guide

> How to add, configure, and maintain a provider adapter.

## 1. When to Add a Provider

Add a provider adapter when you need to:
- Discover skills from a new ecosystem (e.g., a new AI vendor, a new framework).
- Normalize a provider-specific skill format into the Universal Skill Standard.
- Track upstream versions and licenses for compliance.

Do NOT add a provider adapter if the source is untrusted or its license forbids metadata reference.

## 2. Adapter Structure

Every adapter lives in `providers/<name>/` and contains:

```
providers/<name>/
├── adapter.yaml             # data-driven config
├── discovery.yaml           # source / repo / file patterns
├── parser.py                # provider format -> Universal Skill
├── README.md                # overview + limitations
└── provenance.template.json # provenance record template
```

## 3. adapter.yaml

```yaml
name: <provider>
display_name: <Human Name>
license_posture: reference-and-metadata   # or per-repo, reference, opt-in
default_source_priority: 2                # 1=docs, 2=github, 3=verified, 4=trusted, 5=community
endpoints:
  docs: <url>
  github: <url>
  api: <url>                  # optional
parsers:
  skill_format: <format-id>   # e.g., skill-md, modelfile, prompt-file
  metadata_format: <format>   # json, yaml, frontmatter
resilience:
  retry: 3
  timeout: 30
  fail_safe: quarantine
```

## 4. discovery.yaml

```yaml
repositories:
  - url: <git-url>
    branch: main
    paths:
      - "skills/*"
      - "docs/agent-skills/*"
    trusted: true

documentation:
  - url: <docs-url>
    crawl_depth: 2
    trusted: true

skill_files:
  - "SKILL.md"
  - "skill.md"
  - ".skill.md"
  - "<provider>-skill.yaml"
```

## 5. parser.py

The parser implements:

```python
def parse(raw_skill_path: str) -> UniversalSkill:
    """
    Parse provider-specific skill into Universal Skill Standard.
    Returns a UniversalSkill object with metadata, SKILL.md, and references.
    Fails safe: any unrecognized format raises ParserError -> quarantine.
    """
```

The parser MUST:
- Detect and preserve license information.
- Record provenance (provider, repository, source_path, commit, version, retrieved_at, source_url).
- Map provider-specific fields onto the Universal metadata schema.
- Never overwrite an existing skill silently.

## 6. Registration

Add the provider to `registry/providers.json`:

```json
{
  "providers": [
    {
      "name": "<name>",
      "display_name": "<Human Name>",
      "adapter_path": "providers/<name>/",
      "license_posture": "reference-and-metadata",
      "status": "active",
      "last_discovered": null
    }
  ]
}
```

Add to `config/providers.yaml`:

```yaml
providers:
  <name>:
    enabled: true
    license_posture: reference-and-metadata
```

## 7. Validation

```bash
vibe-skills discover --provider <name>
vibe-skills scan <name>
vibe-skills list --provider <name>
```

## 8. Maintenance

- Run `vibe-skills update --provider <name>` on a schedule to detect upstream changes.
- Review quarantined skills before unblocking.
- Update `adapter.yaml` endpoints when the upstream API/repo structure changes.
- Record any provider-specific limitations in `README.md`.

## 9. Resilience Rules

- All URLs and patterns are data-driven.
- Parsers fail safe: unrecognized formats quarantine rather than crash.
- Version detection records commit SHA / tag / version.
- Update detection compares recorded upstream version against current upstream.
- Network failures retry up to `resilience.retry` times, then fail safe.

## 10. License Compliance

- If the source license forbids redistribution, set `license_posture: reference-and-metadata` and store only metadata + source URL.
- If the license is unclear, quarantine the skill and surface to the operator.
- Never strip attribution. Never re-license third-party content.
