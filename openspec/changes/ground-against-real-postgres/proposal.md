# Compare predictions with a real Postgres

## Why

Every check in this repository compares the model with itself. No test applies a migration to a
Postgres server and compares the catalogs. Until one does, the model can be consistent and wrong. The
gaps in `close-transition-gaps` were found by reading the code. This test would have found them.

## What Changes

- Start a temporary Postgres 17.6 inside a Bazel test, with no container.
- Apply a migration, read the catalog with fixed queries, and compare canonical keys with the prediction.
- Compare the locks a migration takes with the locks predicted.
- Print what the comparison leaves out.

## Capabilities

### New Capabilities
- `postgres-grounding`: The model agrees with a real server

### Modified Capabilities
None.

## Impact

- Development-only dependencies on rules_postgres and the Postgres source.
- Slow. It belongs in its own CI job.
- Start with the statements that `step` models today; it does not need to wait for full coverage.
