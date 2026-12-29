## ADDED Requirements

### Requirement: Validity is checked by computation
A migration SHALL be valid only when every statement is accepted and the result equals the declared end state.

#### Scenario: Wrong end state
- **WHEN** a column is missing from the declared end
- **THEN** the theorem does not compile

#### Scenario: Swapped statements
- **WHEN** two statements that do not commute are reordered
- **THEN** the theorem does not compile

### Requirement: Chains connect
A chain SHALL be valid only when each migration starts from the previous one's end.

#### Scenario: A gap in the chain
- **WHEN** one migration starts from a state that nothing produces
- **THEN** the chain is not valid

### Requirement: Transaction rules
A migration SHALL be refused when a statement that cannot run in a transaction is grouped with others.

#### Scenario: Concurrent index
- **WHEN** `CREATE INDEX CONCURRENTLY` is in a transaction with other statements
- **THEN** the migration is refused
