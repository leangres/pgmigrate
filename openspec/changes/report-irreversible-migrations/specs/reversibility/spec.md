## ADDED Requirements

### Requirement: Inverse or none
The inverse of a statement SHALL be another statement or none, for every statement.

#### Scenario: Add an enum value
- **WHEN** a migration adds an enum value
- **THEN** the inverse is none

### Requirement: Inverses are proven
When an inverse exists, applying both SHALL give the original canonical state on the checked examples.

#### Scenario: Rename and rename back
- **WHEN** a column is renamed
- **THEN** the inverse restores the name
