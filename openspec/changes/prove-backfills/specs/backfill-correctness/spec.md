## ADDED Requirements

### Requirement: Backfill removes nulls
An update of every row where a column is null SHALL be proven to leave none, when its expression is never null.

#### Scenario: The expression can be null
- **WHEN** the caller cannot show that the expression is never null
- **THEN** the theorem does not apply

### Requirement: Triggers and policies are checked
A backfill SHALL be refused when an update trigger exists on the table, or when a policy can hide rows from the role that runs it.

#### Scenario: A trigger resets the column
- **WHEN** the table has an update trigger
- **THEN** the check fails and names the trigger

### Requirement: The race is visible
A sequence that sets `NOT NULL` with no earlier check constraint SHALL NOT be classified as online.

#### Scenario: Three-step recipe
- **WHEN** the constraint is not added before the backfill
- **THEN** the sequence is not online

### Requirement: Limits are stated
The documentation SHALL list what is assumed: three-valued logic beyond `IS NULL`, batched updates, and the server's own `UPDATE`.

#### Scenario: Read the theorem
- **WHEN** a reader looks at the backfill theorem
- **THEN** its assumptions are named beside it
