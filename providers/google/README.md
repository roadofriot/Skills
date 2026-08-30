# Google Provider Adapter

> Adapter for the Google ecosystem.

## Overview
Gemini API, Vertex AI, Firebase, multimodal, tool calling.

## Source Priority
Official documentation → https://ai.google.dev
Official GitHub → https://github.com/google

## License Posture
**reference-and-metadata** — see [`docs/PROVIDER_MATRIX.md`](../../docs/PROVIDER_MATRIX.md).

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
Detected format: `gemini-skill`

## Resilience
- All URLs and patterns are data-driven.
- Parser fails safe (unrecognized format → quarantine).
- Version detection records commit SHA / tag / version.
- Update detection compares recorded upstream version against current upstream.

## Known Limitations
- Gemini API, Vertex AI, Firebase, multimodal, tool calling.

## Usage
```bash
vibe-skills discover --provider google
vibe-skills scan google
vibe-skills list --provider google
```
