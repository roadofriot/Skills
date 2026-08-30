# Contributing

> How to contribute to the Universal Vibe Coding Skill Platform.

## 1. Code of Conduct

Be respectful, constructive, and assume good intent. Contributions that violate the safety rules in [`docs/SECURITY.md`](SECURITY.md) will be rejected.

## 2. Ways to Contribute

- **Report bugs** via issues.
- **Suggest skills** via issues tagged `skill-request`.
- **Author skills** following [`docs/CREATING_SKILLS.md`](CREATING_SKILLS.md).
- **Add provider adapters** following [`docs/PROVIDER_GUIDE.md`](PROVIDER_GUIDE.md).
- **Improve benchmarks** following [`docs/BENCHMARKING.md`](BENCHMARKING.md).
- **Fix bugs** via pull requests.

## 3. Pull Request Workflow

1. Fork the repository.
2. Create a feature branch: `git checkout -b feat/<short-description>`.
3. Implement changes following the engineering rules below.
4. Run tests: `pytest tests/`.
5. Run security: `vibe-skills scan <affected-skills>`.
6. Open a pull request with a clear description.

## 4. Engineering Rules

Contributions MUST follow:

```
DRY, SOLID, KISS, Clean Architecture, Separation of Concerns,
Type Safety, Error Handling, Observability, Security by Default,
Least Privilege, Fail Safe
```

Prefer simple architecture over unnecessary microservices. Do not introduce a database unless the platform actually needs persistent registry/search/evaluation data.

## 5. Skill Contribution Rules

- Every skill MUST pass `vibe-skills scan` and `vibe-skills test`.
- Every skill MUST have `metadata.json`, `SKILL.md`, and at least one test.
- Every skill MUST record provenance.
- Restricted-content skills store metadata + source URL only.
- Attribution is never removed.

## 6. Provider Adapter Rules

- Every adapter MUST be data-driven (no hardcoded URLs in parsers).
- Every adapter MUST fail safe.
- Every adapter MUST preserve license information.
- Every adapter MUST record upstream commit / version.

## 7. Security Rules

Contributions MUST NOT:
- Execute unknown scripts automatically.
- Trust arbitrary skill repositories.
- Expose secrets to skills.
- Run destructive commands without authorization.
- Overwrite existing project files blindly.
- Silently resolve dangerous conflicts.
- Claim a skill is official without verification.
- Remove source attribution.
- Redistribute restricted content.
- Hardcode API keys.
- Publish unverified skills.

## 8. Testing Requirements

- New engine code requires unit tests.
- New skills require at least one regression test.
- New adapters require parser tests and at least one integration test.
- Bug fixes require a regression test that would have caught the bug.

## 9. Documentation

- New features require documentation updates.
- New skills require `README.md` and `SKILL.md`.
- New adapters require `providers/<name>/README.md`.

## 10. Licensing

By contributing, you agree that your contributions are licensed under the MIT license for platform code and original documentation. Third-party skills retain their upstream licenses.
