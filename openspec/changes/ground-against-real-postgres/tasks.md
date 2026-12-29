# Tasks

## 1. Harness

- [ ] 1.1 Build Postgres 17.6 and run `initdb` and `pg_ctl` inside a test, with no host Postgres.
- [ ] 1.2 Read the catalog with fixed queries into the canonical form. Verify against a hand-written schema.

## 2. Comparison

- [ ] 2.1 Compare a suite with one migration per modeled statement, and the refusals. Record each disagreement.
- [ ] 2.2 Compare locks after `classify-hazards-and-locks` lands.
- [ ] 2.3 Remove one effect from `step` and confirm that the test fails.
- [ ] 2.4 Run it in its own CI job.
