---
name: pgmigrate-extend-step
description: Teach pgmigrate's step a new statement, precondition or effect, or fix one that it gets wrong. Use for edits to lean/Pg/Migrate/Step.lean.
---

# Extend the transition

`step` answers whether a statement may run against a catalog. Accepting a statement and ignoring part of it is the worst mistake here, because every theorem above it then says too much.

1. List everything the statement can say: each clause, default and option.
2. For each one, either model it or return `unsupported` with a name that a reader will recognize.
3. Put every check in `elabStmt`. Put every write in `applyEffect`, which cannot fail.
4. Look up Postgres's own check in `src/backend/commands/`, and name the function in a comment.
5. Write every row that Postgres writes: a primary key makes a constraint, an index and a dependency.
6. Resolve names with their schema. Do not store 0 for an identifier that you could not resolve; refuse.
7. Pin at least one accepting case and one refusing case for each precondition in `StepTest.lean`. Start one test from an empty state and build up through `run`, so that it uses rows that `step` wrote itself.
8. Break the check, confirm that a pin fails, and restore it.

## Do not change

- `Fold.lean`. It keeps the quirks of the tool that it replaced, under an equivalence claim.
- The `*_is_catalog_identity` theorems. They say that data statements leave the catalog alone.

## If the state cannot hold it

Return `unsupported` now, and add the table or flag to pgcatalog in its own change. Release pgcatalog first.
