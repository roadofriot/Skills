# NVIDIA Provider Adapter

> Adapter for the NVIDIA ecosystem.

## Overview
NeMo, NIM, TensorRT-LLM, AI Blueprints, CUDA, Physical AI.

## Source Priority
Official documentation → https://developer.nvidia.com
Official GitHub → https://github.com/NVIDIA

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
Detected format: `nemo-skill`

## Resilience
- All URLs and patterns are data-driven.
- Parser fails safe (unrecognized format → quarantine).
- Version detection records commit SHA / tag / version.
- Update detection compares recorded upstream version against current upstream.

## Known Limitations
- NeMo, NIM, TensorRT-LLM, AI Blueprints, CUDA, Physical AI.

## Usage
```bash
vibe-skills discover --provider nvidia
vibe-skills scan nvidia
vibe-skills list --provider nvidia
```
