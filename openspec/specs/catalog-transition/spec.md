# Catalog transition

## Purpose
Decide whether a statement may run against a catalog, and what the catalog is afterward.

## Requirements

### Requirement: Checks are separate from writes
`step` SHALL be the composition of a check that can fail and a list of writes that cannot. Evidence: `elabStmt` and `applyEffect` in `lean/Pg/Migrate/Step.lean`.

#### Scenario: Read what a statement does
- **WHEN** a tool needs the effect of a statement
- **THEN** it reads the effect list and does not match on the statement again

### Requirement: Typed refusals
`step` SHALL refuse a statement that names a missing schema, relation, column or constraint, or that creates one that exists, with an error that says which. Evidence: `//lean:step_test`.

#### Scenario: Alter a missing column
- **WHEN** `SET NOT NULL` names a column that the table does not have
- **THEN** the result is a column-not-found error

#### Scenario: Re-run a guarded statement
- **WHEN** a column is added with `IF NOT EXISTS` and is already there
- **THEN** the result is success with no writes

### Requirement: Unmodeled statements are refused
`step` SHALL return an unsupported error for a statement that it does not model. Known exceptions, tracked in `close-transition-gaps`: the four row-security actions and the constraints of a `CREATE TABLE` are accepted and recorded nowhere, column types are stored as 0, and dropping a column does not look at what uses it.

#### Scenario: Change a column type
- **WHEN** a migration contains `ALTER COLUMN … TYPE`
- **THEN** the result is an unsupported error

### Requirement: Drops respect dependencies
Dropping a table SHALL fail under `RESTRICT` when a `normal` dependency points at it, and under `CASCADE` SHALL remove the dependent relations too. `step` never writes dependencies itself, so this holds for states that already carry them. Evidence: `//lean:step_test`.

#### Scenario: Cascade through views
- **WHEN** a table is dropped with `CASCADE` and two views depend on it
- **THEN** all three relations are removed

#### Scenario: The closure does not converge
- **WHEN** the dependency search stops before a fixed point
- **THEN** the drop is refused

### Requirement: Runs report where they stopped
`run` SHALL apply statements in order and stop at the first refusal, with its position. Evidence: `//lean:step_test`.

#### Scenario: The second statement fails
- **WHEN** the second of two statements names a missing column
- **THEN** the error carries index 1

### Requirement: Data statements leave the catalog alone
`INSERT`, `UPDATE` and `DELETE` SHALL leave the catalog state unchanged. This is proven for every state and statement, and for every script made only of them. It is a claim about the statement. A trigger that runs DDL is outside it. Evidence: the `*_is_catalog_identity` theorems.

#### Scenario: A backfill script
- **WHEN** a script contains only data statements
- **THEN** the catalog after it equals the catalog before it
