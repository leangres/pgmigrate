# Prove that a backfill establishes its constraint

## Why

The usual recipe is add a column, backfill it, then `SET NOT NULL`. The last step scans the table
under an exclusive lock, and a concurrent insert between the last two steps makes it fail. The safe
form has six steps and adds the check constraint as `NOT VALID` before the backfill. Nothing here can
tell the two apart, because the model has no rows.

## What Changes

- Give `UPDATE` a meaning over rows.
- Prove that a backfill leaves no null in its column, under named assumptions.
- Check the two conditions that break a backfill silently: an update trigger on the table, and a policy that hides rows.
- Accept the six-step form and refuse the three-step form.

## Capabilities

### New Capabilities
- `backfill-correctness`: A backfill establishes the invariant the next statement needs

### Modified Capabilities
None.

## Impact

- Needs pgast's `add-dml-tower`, pgcatalog's `extend-catalog-kernel`, and `classify-hazards-and-locks`.
- That Postgres's `UPDATE` matches the Lean meaning stays a named assumption.
