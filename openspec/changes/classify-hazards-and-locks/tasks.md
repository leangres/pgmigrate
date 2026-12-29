# Tasks

## 1. State-independent

- [ ] 1.1 Add hazards and locks for each statement, with one pin each.
- [ ] 1.2 Transcribe the conflict table from Postgres source with a reference, and prove symmetry.
- [ ] 1.3 Add the policy check. Verify that a build fails on a migration above its limit.

## 2. State-dependent

- [ ] 2.1 Refine `SET NOT NULL`, `ADD COLUMN … DEFAULT` and `ALTER COLUMN TYPE` with the catalog state. Verify with a pin on each side of each rule.
