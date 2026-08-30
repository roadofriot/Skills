# Security

> Operator security handbook. See also [`docs/SECURITY_MODEL.md`](SECURITY_MODEL.md).

## 1. Daily Operations

- Review `security/reports/quarantine.log` daily.
- Review `vibe-skills doctor` output for policy drift.
- Keep `security/policies/` and `config/security.yaml` in sync with organizational standards.
- Rotate any secrets flagged by the secret detector.

## 2. Quarantine Workflow

1. Skill fails a security stage → moved to `security/quarantine/<skill>/`.
2. Operator reviews the scan report in `security/reports/<skill>-<timestamp>.json`.
3. If the failure is a false positive, operator may approve with a documented reason.
4. If the failure is real, operator either patches the skill or permanently blocks it.
5. Approvals are logged in `security/reports/approvals.log`.

## 3. Sandbox Hardening

- Prefer Docker-based sandbox where Docker is available.
- Restrict network access by default.
- Restrict filesystem writes to `/tmp/sandbox/<skill>/`.
- Enforce CPU / memory / timeout limits.
- Never propagate secrets into the sandbox environment.

## 4. Secret Management

- Secrets live in `.env`, environment variables, or OS keychain.
- `config/` files reference secrets by name, never by value.
- `.env` is in `.gitignore` and NEVER committed.
- The secret detector scans every imported skill for leaked credentials.

## 5. Policy Files

| File | Purpose |
|------|---------|
| `security/policies/allowed_licenses.yaml` | Licenses that may be copied |
| `security/policies/allowed_providers.yaml` | Providers enabled for discovery |
| `security/policies/blocked_commands.yaml` | Hard-blocked shell commands |
| `security/policies/blocked_patterns.yaml` | Hard-blocked content patterns |
| `security/policies/trust_thresholds.yaml` | Minimum scores for publication |

## 6. Incident Response

If a skill is found to have executed malicious behavior:
1. Immediately quarantine the skill.
2. Rotate any secrets that may have been exposed.
3. Audit sandbox logs in `security/reports/sandbox/`.
4. File an incident report in `security/reports/incidents/`.
5. Block the upstream provider until remediation.

## 7. Compliance

- Every skill carries `license`, `provenance`, and `sources` fields.
- Restricted-content skills store metadata + source URL only.
- Attribution is never removed.
- The audit trail in `security/reports/` supports compliance review.

## 8. Prohibited Actions

- Never disable the sandbox for production skills.
- Never auto-execute unknown scripts.
- Never trust an unknown repository without review.
- Never expose secrets to skills.
- Never run destructive commands without explicit authorization.
- Never overwrite existing project files blindly.
- Never silently resolve dangerous conflicts.
- Never claim a skill is official without verification.
- Never redistribute restricted content.
- Never hardcode API keys.
- Never publish unverified skills.
