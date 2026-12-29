# Report migrations that cannot be undone

## Why

Some statements have no inverse. Postgres cannot remove an enum value, and a dropped column's data is
gone. A team usually learns this during an incident.

## What Changes

- Compute an inverse for a statement in a given state, or none.
- Prove that applying a statement and then its inverse gives the original catalog.
- Report the first statement in a migration that has no inverse.

## Capabilities

### New Capabilities
- `reversibility`: Which migrations can be undone

### Modified Capabilities
None.

## Impact

- New module over `step`. Needs `close-transition-gaps`.
- Covers the catalog only. Undoing a schema change does not bring data back.
