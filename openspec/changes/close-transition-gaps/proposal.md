# Make the transition refuse or model everything it accepts

## Why

`step` accepts statements that it does not fully model. That makes a proof over it misleading in
both directions. The code is `lean/Pg/Migrate/Step.lean`. The first four, and the
acceptance of a constraint on a missing column, were confirmed by running `step` on small states. The
rest are plain in the source.

- `CREATE TABLE` drops the table's constraints. A table created through `step` has no primary key, so a valid foreign key to it is refused.
- No effect writes an index or a dependency. `RESTRICT` has nothing to find for objects created through `step`, and adding a `UNIQUE` constraint does not make the columns a valid foreign key target.
- Column types are stored as 0, in both `CREATE TABLE` and `ADD COLUMN`. A type that does not exist is accepted.
- The four row-security actions succeed and record nothing.
- `DROP COLUMN` ignores its `RESTRICT`/`CASCADE` and any constraint on the column.
- `ADD CONSTRAINT` does not check that its columns exist, on either table, and does not store them.
- A foreign key's target is always looked up in `public`.
- Errors leave out the schema name.

Issue #6 in the program repository tracks the transition.

## What Changes

- Refuse, as unsupported, each case above until it is modeled.
- Then model types, constraints, their indexes and their dependencies.
- Carry qualified names in errors.
- Support `SET DEFAULT`, `DROP DEFAULT`, `ALTER COLUMN TYPE`, `RENAME TO`, `SET SCHEMA`, `CREATE INDEX` and the remaining `DROP` targets.

## Capabilities

### New Capabilities
None.

### Modified Capabilities
- `catalog-transition`: Nothing is accepted and ignored

## Impact

- `Step.lean` and `StepTest.lean`. `Fold` is not touched.
- Needs pgcatalog's `match-foreign-key-targets-like-postgres` for foreign keys, and `extend-catalog-kernel` for row security.
- A qualified foreign key target needs a change in pgast, where the reference is a plain string.
- **BREAKING**: error values change shape, and some runs that succeeded are refused.
