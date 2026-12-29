# Working on pgmigrate

Decides what a migration does to the catalog, and whether it may run. It sits at the top of the module graph.

[README.md](README.md) explains the module. [openspec/README.md](openspec/README.md) lists what it does today and what is planned.

## Skill routing

| Task | Skill |
| --- | --- |
| Add or fix a statement, precondition or effect in `step` | [pgmigrate-extend-step](.agents/skills/pgmigrate-extend-step/SKILL.md) |
| Edit or review any `.lean` file | [leangres-proof](.agents/skills/leangres-proof/SKILL.md) |
| Bump, tag, publish, or move a pin | [leangres-release](.agents/skills/leangres-release/SKILL.md) |
| Think through an idea, or write a change | [openspec-explore](.agents/skills/openspec-explore/SKILL.md), [openspec-propose](.agents/skills/openspec-propose/SKILL.md) |
| Implement a change | [openspec-apply-change](.agents/skills/openspec-apply-change/SKILL.md) |
| Revise, sync or archive a change | [openspec-update-change](.agents/skills/openspec-update-change/SKILL.md), [openspec-sync-specs](.agents/skills/openspec-sync-specs/SKILL.md), [openspec-archive-change](.agents/skills/openspec-archive-change/SKILL.md) |

Small fixes need no OpenSpec change. Write one when behavior, a public type or another module changes.

## Decisions

- `step` must refuse what it does not model. It has known exceptions; read the change `close-transition-gaps` before you build on it.
- Do not "fix" `Fold`. Its quirks are covered by an equivalence claim. Put checks in `step`.
- Checks go in `elabStmt` and writes go in `applyEffect`.
- Nothing here has been compared with a real Postgres yet. Do not say that it has.
- State what supports a claim: proven for all inputs, checked on concrete data, pinned output, compared with Postgres, assumed, or planned.
- Lean core only. No mathlib, batteries or cslib.
- Published registry versions are immutable. Ask before pushing a tag or a registry entry.
- This repository is public. Do not name private consumers or describe unfixed problems in live systems.
- Use American English. Update the skill or spec when a workflow changes, instead of adding notes here.

## Commands

```sh
bazel test //lean/...
bazel build //lean:pgmigrate_oleans
openspec validate --all --strict --no-interactive
```

CI decides. If the Bazel registry is not reachable, `leangres-proof` has a way to compile the Lean files without Bazel.
