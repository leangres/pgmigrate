# Compare the projection with the transition

## Why

`Fold` rebuilds a catalog from a schema that already ran. `step` predicts one. On a schema that both
accept they should agree, and every disagreement is a finding about the schema or the model. No
target compares them today, because `Fold` reads parsed SQL and `step` reads typed statements.
Issue #6 in the program repository asks for this.

## What Changes

- Add a reader from pgquery's `TopStmt` to pgast's `Stmt`, which fails on forms it does not cover.
- Compare the two results by canonical identity, not by OID.
- Record each disagreement with a reason.

## Capabilities

### New Capabilities
- `projection-agreement`: `Fold` and `step` agree, or the difference is explained

### Modified Capabilities
None.

## Impact

- New module beside `Fold` and `Step`, and a test over a synthetic schema that can be published.
- Needs `close-transition-gaps`. The same reader serves pgast's round trip.
