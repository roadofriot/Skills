# Troubleshooting

> Common issues and fixes.

## 1. `vibe-skills doctor` reports missing providers

**Cause**: `config/providers.yaml` not configured.

**Fix**:
```bash
cp config/providers.yaml.example config/providers.yaml
vibe-skills discover
```

## 2. Skill import fails with `ParserError`

**Cause**: The provider skill format is not recognized by the adapter parser.

**Fix**:
1. Confirm the source is from a supported provider.
2. Check `providers/<name>/adapter.yaml` `parsers.skill_format` matches the source.
3. If the format is genuinely new, extend `providers/<name>/parser.py`.
4. Quarantine the skill and file an issue.

## 3. Skill quarantined after scan

**Cause**: One of the security pipeline stages failed.

**Fix**:
1. Read `security/reports/<skill>-<timestamp>.json`.
2. Identify the failing stage.
3. If false positive: `vibe-skills approve <skill> --reason "<explanation>"`.
4. If real: patch the skill or permanently block it.

## 4. Sandbox execution fails

**Cause**: Docker not available, or sandbox image not built.

**Fix**:
```bash
docker build -t vibe-sandbox security/sandbox/
```

Or switch to subprocess sandbox in `config/security.yaml`:
```yaml
sandbox:
  backend: subprocess
```

## 5. Benchmark hangs

**Cause**: A benchmark task exceeds the default timeout.

**Fix**:
1. Increase the per-task timeout in the benchmark spec.
2. Confirm no network calls are happening (benchmarks must be offline).
3. Run with `--verbose` to identify the hanging step.

## 6. Model Router returns no candidates

**Cause**: No configured model has the required capabilities.

**Fix**:
1. Check `config/models.yaml` for the missing capability.
2. Enable a model that provides it.
3. Or relax the task requirements (e.g., drop `vision` if not essential).

## 7. Registry export is empty

**Cause**: No skills have `status: published`.

**Fix**:
```bash
vibe-skills list --status staging
vibe-skills publish <skill-slug>
```

## 8. CLI reports `Configuration error` (exit 2)

**Cause**: A `config/*.yaml` file is missing or malformed.

**Fix**:
```bash
vibe-skills doctor --verbose
```
The doctor command pinpoints the offending file.

## 9. Fusion produces an empty Universal Skill

**Cause**: Sources have no overlapping capabilities.

**Fix**:
1. Confirm the sources belong to the same capability family.
2. Check duplicate detection thresholds in `config/skills.yaml`.
3. Manually group sources via `vibe-skills group <family> --add <skill>`.

## 10. Update detection reports stale skills

**Cause**: Upstream changed but the recorded commit SHA is unchanged.

**Fix**:
1. Confirm `providers/<name>/adapter.yaml` `endpoints.github` is correct.
2. Run `vibe-skills update --provider <name> --force`.
3. Verify network access to the upstream repository.

## 11. Secrets detected in a skill

**Cause**: A skill contains a hardcoded API key or token.

**Fix**:
1. **Immediately rotate the exposed secret.**
2. Quarantine the skill.
3. Patch the skill to read from environment variables.
4. Re-scan before republishing.

## 12. Performance degradation

**Cause**: Registry grew large; metadata index not cached.

**Fix**:
1. Run `vibe-skills doctor --reindex`.
2. Enable lazy loading (default).
3. Disable optional embeddings if not needed.
