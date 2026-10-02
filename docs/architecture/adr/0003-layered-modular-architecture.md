# ADR-0003: Pragmatic layered/modular architecture

## Status
Accepted.

## Decision
Use `ui`, `application`, `domain`, `algorithms`, and `infrastructure` modules.

## Rejected alternatives

- Monolithic UI with processing logic in widgets: fast initially, difficult to test and extend.
- Full Clean Architecture/DDD with many interfaces/factories/repositories: unnecessary ceremony for
  the size and educational purpose of the application.
