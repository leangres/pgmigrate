# Tasks

## 1. Stop accepting what is not modeled

- [ ] 1.1 Return unsupported for the row-security actions, table constraints, and column drops that touch a constraint. Verify with a refusal pin for each in `StepTest.lean`.
- [ ] 1.2 Check constraint columns on both tables. Verify with pins.

## 2. Model it

- [ ] 2.1 Resolve column types against the snapshot. Verify with a pin for an unknown type.
- [ ] 2.2 Record constraints with their columns, indexes and dependencies. Verify with a two-table foreign key pin that runs from an empty state.
- [ ] 2.3 Store row-security flags after pgcatalog's kernel change is released.
- [ ] 2.4 Add the remaining `ALTER TABLE` actions, `CREATE INDEX` and `DROP` targets, each with an accepting and a refusing pin.
- [ ] 2.5 Qualify names in errors and update the pins.

## 3. Release

- [ ] 3.1 Update `CHANGELOG.md` with every run that changes from success to refusal, and release with the `leangres-release` skill.
