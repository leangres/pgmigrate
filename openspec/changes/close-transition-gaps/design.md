# Design

## Context

The checks live in `elabStmt` and the writes in `applyEffect`. That split stays.

## Decisions

**Refuse first, model second.** The first task group only turns silent successes into refusals. It
is small, needs no other module, and makes every later proof honest. Release it on its own.

**One effect per catalog row.** A primary key becomes three effects: constraint, index, dependency.
Hazard analysis can then read the list without knowing how the statement was written.

**`Fold` stays as it is.** Its behavior is frozen by the equivalence claim.

## Must stay unchanged

The four `*_is_catalog_identity` theorems, `//lean:fold_test` and `//lean:fold_pipeline_test`.
