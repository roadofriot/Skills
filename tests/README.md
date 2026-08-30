# Tests

> pytest-based test suite for the Universal Vibe Coding Skill Platform.

## Run

```bash
pytest tests/ -v
```

## Layout

| File | Coverage |
|------|----------|
| `test_registry.py` | Registry JSON files and catalogs |
| `test_skill_standard.py` | Universal Skill Standard metadata schema |
| `test_providers.py` | Provider adapter structure and YAML validity |
| `test_security.py` | Security scanner configs and policies |
| `test_cli.py` | CLI commands end-to-end |
| `test_fusion.py` | Fusion and duplicate detection contracts |

## Requirements

```
pytest
pyyaml
```
