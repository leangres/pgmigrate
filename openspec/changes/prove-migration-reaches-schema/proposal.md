# State and prove that a migration reaches its schema

## Why

`run` applies statements to a state. Nothing ties a run to the schema that the author meant to end
with. That is the property this module exists for.

## What Changes

- Add a `Migration` with a start state, statements and an intended end state.
- Define validity: running from the start gives exactly the end, compared by canonical identity.
- Add a chain, where each migration starts where the last one ended.
- Mark statements that Postgres does not allow in a transaction, and check the grouping.

## Capabilities

### New Capabilities
- `migration-validity`: A migration is valid when it ends at its declared schema

### Modified Capabilities
None.

## Impact

- New `Pg/Migrate/Migration.lean`. Proofs are by computation on concrete schemas.
- Needs `close-transition-gaps`. Until that lands, a valid result says less than it appears to.
