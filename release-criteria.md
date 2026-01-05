# Aurora Platform Release Criteria — 2026 Q1

A component passes the release gate only if every rule below holds for its service directory at the engineer's branch tip.

1. **Metadata.** `service.yaml` exists and defines all four keys: `name`, `owner`, `version`, `tier`.
2. **Tier.** The `tier` value is `gold` or `silver`.
3. **Source.** `src/main.py` exists.
4. **Tests.** At least one file directly under `tests/` has a name that starts with `test_` and ends with `.py`.
5. **Ownership.** The `owner` value in `service.yaml` equals the engineer who owns the branch that introduced the service (the part of the branch name after `dev/`).

If a component fails, report the first rule it fails in the order above, using exactly these reason codes:

| Rule | Reason code |
| --- | --- |
| 1 | `MISSING_METADATA` |
| 2 | `TIER_NOT_ALLOWED` |
| 3 | `MISSING_SRC` |
| 4 | `MISSING_TESTS` |
| 5 | `OWNER_MISMATCH` |

Approved components must have an empty blocking reason.
