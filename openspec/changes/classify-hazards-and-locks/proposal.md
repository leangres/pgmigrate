# Classify hazards and locks

## Why

A statement can be correct and still take an outage: it can destroy data, rewrite a table, or scan
one under an exclusive lock. Nothing here reports that. Teams can use this before the headline
theorem exists, and the first part needs only the statement type.

## What Changes

- Give each statement a hazard: benign, blocking, scan, rewrite or data loss.
- Give each statement the locks it requests, with Postgres's lock conflict table.
- Add a policy check: no migration above a given hazard unless its source says so.
- Refine hazards with the catalog state: for example, `SET NOT NULL` does not scan when a validated check already covers it.

## Capabilities

### New Capabilities
- `hazard-analysis`: Hazards, locks and the policy check

### Modified Capabilities
None.

## Impact

- New modules over pgast's `Stmt` and the effect list.
- The state-independent part can start now. The refinement needs `close-transition-gaps`, and type changes need pgast's type modifiers.
