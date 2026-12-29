## ADDED Requirements

### Requirement: Reader refuses what it cannot represent
The reader SHALL return an error for a parsed form that has no typed equivalent.

#### Scenario: An unmodeled clause
- **WHEN** the parsed statement has a clause that `Stmt` lacks
- **THEN** the reader fails and names the clause

### Requirement: Agreement up to identity
On a schema that both accept, the canonical keys of the two results SHALL be equal, except for listed differences.

#### Scenario: A new disagreement
- **WHEN** a change makes the two differ in a way that is not listed
- **THEN** the test fails and prints the keys
