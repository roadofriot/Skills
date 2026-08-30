# Microsoft Provider Adapter

> Adapter for the Microsoft ecosystem.

## Overview
Azure, .NET, VS Code, semantic kernel.

## Source Priority
Official documentation → https://learn.microsoft.com
Official GitHub → https://github.com/microsoft

## License Posture
**reference** — see [`docs/PROVIDER_MATRIX.md`](../../docs/PROVIDER_MATRIX.md).

- `reference-and-metadata`: skill content is NOT copied; only metadata + source URL stored.
- `per-repo`: license checked per source; copied only when redistributable.
- `reference`: documentation referenced; adapter exposes install mechanism.
- `opt-in`: disabled by default; user must explicitly enable.

## Files
| File | Purpose |
|------|---------|
| `adapter.yaml` | Data-driven config |
| `discovery.yaml` | Source / repo / file patterns |
| `parser.py` | Provider format → Universal Skill |
| `provenance.template.json` | Provenance record template |
| `README.md` | This file |

## Skill Format
Detected format: `various`

## Resilience
- All URLs and patterns are data-driven.
- Parser fails safe (unrecognized format → quarantine).
- Version detection records commit SHA / tag / version.
- Update detection compares recorded upstream version against current upstream.

## Known Limitations
- Azure, .NET, VS Code, semantic kernel.

## Usage
```bash
vibe-skills discover --provider microsoft
vibe-skills scan microsoft
vibe-skills list --provider microsoft
```
