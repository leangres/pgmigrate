## ADDED Requirements

### Requirement: Predicted and real catalogs match
For each migration in the suite, the canonical keys from `step` SHALL equal those read from a server that ran it.

#### Scenario: The model misses an index
- **WHEN** the server creates an index that `step` does not predict
- **THEN** the test fails and prints the key

### Requirement: Refusals match
A statement that `step` refuses for a failed precondition SHALL also fail on the server.

#### Scenario: A valid statement is refused
- **WHEN** the server accepts what `step` refuses
- **THEN** the test fails

### Requirement: Omissions are printed
The test output SHALL list every column and table that is not compared.

#### Scenario: Access control is not modeled
- **WHEN** the suite runs
- **THEN** the output names the access-control columns as not compared

### Requirement: Locks match
The locks seen in `pg_locks` during a statement SHALL equal the predicted ones.

#### Scenario: A wrong lock level
- **WHEN** the model predicts a weaker lock than the server takes
- **THEN** the test fails
