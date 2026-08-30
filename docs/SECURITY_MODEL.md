# Security Model

> Trust model, sandboxing, and quarantine rules for the Universal Vibe Coding Skill Platform.

## 1. Trust Posture

**Every external skill is untrusted until scanned, sandboxed, and approved.**

No skill from any provider — official or community — bypasses the security pipeline. The pipeline runs on import, on update, and on any fusion that introduces new content.

## 2. Security Pipeline

```
Imported Skill
     |
     v
Malware Scan
     |
     v
Prompt Injection Detection
     |
     v
Dangerous Command Detection
     |
     v
Secret Detection
     |
     v
Dependency Scan
     |
     v
License Scan
     |
     v
Script Analysis
     |
     v
Sandbox Execution
     |
     v
Security Result
```

Each stage produces a structured report stored in `security/reports/<skill>-<timestamp>.json`. Any stage failure quarantines the skill.

## 3. Scanner Configuration

`security/scanner/` contains:

| File | Purpose |
|------|---------|
| `malware.yaml` | Signatures + heuristics for malicious content |
| `prompt_injection.yaml` | Patterns for injection, jailbreak, and instruction override |
| `dangerous_commands.yaml` | Blocked shell commands (rm -rf, curl|sh, chmod 777, etc.) |
| `secret_patterns.yaml` | API key, token, private key regexes |
| `dependency_rules.yaml` | Vulnerable package version ranges |
| `license_rules.yaml` | Allowed, restricted, and forbidden licenses |
| `script_rules.yaml` | Static analysis rules for scripts |

Integration with **NVIDIA SkillSpector** (or an equivalent scanner) is supported where technically and legally appropriate. The integration is opt-in via `config/security.yaml`.

## 4. Sandbox

Scripts are **never** executed directly on the host. The sandbox supports:

- Docker container isolation (preferred where Docker is available)
- bubblewrap (`bwrap`) on Linux
- Sandboxed subprocess with restricted filesystem and network
- Resource limits: CPU, memory, timeout
- Restricted environment variables (no secrets propagated)

The sandbox fails safe: any error terminates the script and quarantines the skill.

### 4.1 Sandbox Policy

| Capability | Default |
|------------|---------|
| Filesystem write | `/tmp/sandbox/<skill>/` only |
| Network access | Denied |
| Environment variables | Whitelist only |
| CPU limit | 1 core |
| Memory limit | 512 MB |
| Timeout | 60 seconds |

## 5. Quarantine

A skill is quarantined when any of:
- Malware scan reports a positive.
- Prompt-injection patterns match.
- Dangerous commands are detected.
- Secrets are detected in skill content.
- Vulnerable dependencies are present.
- License is forbidden.
- Script analysis reports a critical issue.
- Sandbox execution fails or produces forbidden output.

Quarantined skills are moved to `security/quarantine/<skill>/` and marked `security_status: quarantined` in `metadata.json`. They are never routed to a model.

## 6. Secrets Handling

- Secrets are NEVER stored in source code.
- Secrets are NEVER propagated into the sandbox environment.
- Secrets are loaded from `.env`, environment variables, or OS secret storage at runtime.
- The secret detector scans every imported skill for leaked credentials.
- `config/` files contain only non-secret configuration; secrets are referenced by name, not value.

## 7. Policies

`security/policies/` contains operator-defined policies:

| Policy | Controls |
|--------|----------|
| `allowed_licenses.yaml` | Licenses that may be copied into the platform |
| `allowed_providers.yaml` | Providers enabled for discovery |
| `blocked_commands.yaml` | Hard-blocked shell commands |
| `blocked_patterns.yaml` | Hard-blocked content patterns |
| `trust_thresholds.yaml` | Minimum quality + security scores for publication |

## 8. Audit Trail

Every security decision is recorded:
- Scan reports in `security/reports/`.
- Quarantine events in `security/reports/quarantine.log`.
- Sandbox execution logs in `security/reports/sandbox/`.
- Policy overrides require explicit operator action and are logged.

## 9. Operator Responsibilities

Operators MUST:
- Review quarantined skills before unblocking.
- Keep `config/security.yaml` and `security/policies/` up to date.
- Rotate any secrets detected by the scanner.
- Never disable the sandbox for production skills.

## 10. Prohibited Actions

The platform NEVER:
- Executes unknown scripts automatically.
- Trusts arbitrary skill repositories.
- Exposes secrets to skills.
- Runs destructive commands without explicit authorization.
- Overwrites existing project files blindly.
- Silently resolves dangerous conflicts.
- Claims a skill is official without verification.
- Removes source attribution.
- Redistributes restricted content.
- Hardcodes API keys.
- Publishes unverified skills.
