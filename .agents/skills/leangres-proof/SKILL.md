---
name: leangres-proof
description: Write, change or review Lean theorems, pins and tests in a leangres module, and check them. Use for any edit to a .lean file.
---

# Lean work in leangres

## Rules

- Import Lean core only. Do not add mathlib, batteries or cslib.
- Do not commit `sorry`. Do not add an axiom without listing what it assumes beside it.
- Match on every constructor. A catchall case hides the next one that is added.
- Say what a result shows: proven for all inputs, checked on concrete data, pinned output, compared with Postgres, or assumed. `native_decide` also trusts the Lean compiler, so do not call its results kernel-checked.

## Break it on purpose

A theorem that stays green when its subject is broken is not evidence. For each new theorem, pin or gate:

1. Change the definition that it constrains.
2. Confirm that it fails, and read the error to see that it fails for that reason.
3. Restore the definition. Say in the pull request what you broke.

## Traps

- `Polyglot.Sql.Ast.Expr` is a nested inductive. Structural recursion over it is rejected, and well-founded recursion does not reduce under `rfl`. Index the evaluator by fuel, and prove fuel monotonicity before any theorem over all expressions.
- `String.splitOn` does not reduce. Write a structural splitter over the character list.
- A field with a default value cannot mention a member of its own `mutual` block. Use a smart constructor outside the block.
- Large nested blocks should derive nothing. `DecidableEq` on them fails or takes minutes.
- `native_decide` over large data can hit `maxRecDepth`. Raise it for that one declaration.

## Check

CI runs Bazel, and that result decides. Locally:

```sh
bazel test //lean/...
```

If the Bazel registry is not reachable, compile with a plain `lean` binary of the version in
`tools/lake/lean-toolchain`. The other module repositories must be checked out beside this one:

```sh
python3 .agents/skills/leangres-proof/scripts/check_lean.py              # everything here
python3 .agents/skills/leangres-proof/scripts/check_lean.py Pg/Foo.lean  # one file and its imports
```

The script skips files that import generated fixtures, and reports them. It uses the sibling
checkouts as they are, which may be newer than the versions pinned in `MODULE.bazel`. Do not
report its result as a Bazel or CI result.
