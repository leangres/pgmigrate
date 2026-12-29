## MODIFIED Requirements

### Requirement: Unmodeled statements are refused
`step` SHALL return an unsupported error for a statement, or a part of a statement, that it does not model. It SHALL NOT succeed while leaving out something the statement says.

#### Scenario: Change a column type
- **WHEN** a migration contains a form of `ALTER COLUMN … TYPE` that is not modeled
- **THEN** the result is an unsupported error

#### Scenario: Enable row security before it is modeled
- **WHEN** the catalog state has no row-security flag
- **THEN** the result is an unsupported error and not success

## ADDED Requirements

### Requirement: Constraints bring their indexes
Creating a primary key or unique constraint SHALL also record its index and the dependency between them, in `CREATE TABLE` and in `ADD CONSTRAINT`.

#### Scenario: Reference a new table
- **WHEN** one table is created with a primary key and a second references it
- **THEN** both statements are accepted

### Requirement: Column types resolve
A column SHALL be added with the identifier of its type, and an unknown type SHALL be refused.

#### Scenario: Misspelled type
- **WHEN** a column uses a type that does not exist
- **THEN** the result is a type-not-found error

### Requirement: Constraint columns exist
Adding a constraint SHALL fail when it names a column that its table, or the referenced table, does not have.

#### Scenario: Unknown referenced column
- **WHEN** a foreign key references a column that does not exist
- **THEN** the result is a column-not-found error

### Requirement: Column drops respect constraints
Dropping a column SHALL fail under `RESTRICT` when another object depends on it.

#### Scenario: Referenced column
- **WHEN** a foreign key in another table references the column
- **THEN** the drop is refused under `RESTRICT`
