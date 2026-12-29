## ADDED Requirements

### Requirement: Every statement has a hazard
Classification SHALL match on every statement with no catchall case.

#### Scenario: Drop a column
- **WHEN** a migration drops a column
- **THEN** it is classified as data loss

### Requirement: Locks follow Postgres
The lock conflict table SHALL be Postgres's, and SHALL be proven symmetric.

#### Scenario: A transcription error
- **WHEN** one entry of the table is wrong on one side
- **THEN** the symmetry proof fails

### Requirement: Policy check
A build SHALL be able to refuse a migration above a hazard limit.

#### Scenario: Data loss without a marker
- **WHEN** a migration drops a column and its source does not allow data loss
- **THEN** the build fails

### Requirement: Online is a limited claim
A result of "online" SHALL be documented as a claim about the locks requested. It does not say that a migration will not wait.

#### Scenario: A long transaction is open
- **WHEN** an online migration queues behind another transaction
- **THEN** the documentation says that this is not covered
