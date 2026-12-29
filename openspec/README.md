# pgmigrate OpenSpec

`specs/` says what this module does today, and each requirement names the target or
file that shows it. `changes/` holds proposed work. A change is a plan, not a
capability: nothing in it is true until its tasks are done and it is archived.

## Specs

| Spec | Covers |
| --- | --- |
| [catalog-projection](specs/catalog-projection/spec.md) | `Fold` |
| [catalog-transition](specs/catalog-transition/spec.md) | `step` and `run` |

## Open changes

| Change | What it closes |
| --- | --- |
| [close-transition-gaps](changes/close-transition-gaps/proposal.md) | `step` accepts statements that it does not fully model |
| [compare-fold-and-step](changes/compare-fold-and-step/proposal.md) | No target compares the two |
| [ground-against-real-postgres](changes/ground-against-real-postgres/proposal.md) | No target compares the model with a server |
| [prove-migration-reaches-schema](changes/prove-migration-reaches-schema/proposal.md) | A run is not tied to an intended schema |
| [classify-hazards-and-locks](changes/classify-hazards-and-locks/proposal.md) | No hazard, lock or policy check |
| [prove-backfills](changes/prove-backfills/proposal.md) | The model has no rows |
| [report-irreversible-migrations](changes/report-irreversible-migrations/proposal.md) | No inverse |

Start with the first task group of `close-transition-gaps`. Every theorem in the other changes
means less until `step` stops accepting what it does not model.

## Commands

```sh
npm install -g @fission-ai/openspec@2.4.2
openspec list
openspec status --change NAME
openspec validate --all --strict --no-interactive
```

CI runs the last command on every pull request. The `openspec-*` skills in
`.agents/skills` are OpenSpec 2.4.2's own output. Refresh them with `openspec update`
instead of editing them.
