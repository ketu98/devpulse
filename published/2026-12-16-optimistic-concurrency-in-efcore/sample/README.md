## What this demonstrates

This POC shows how Entity Framework Core (EF Core) uses optimistic concurrency to prevent race conditions when updating entities in a database. It demonstrates that EF Core automatically detects conflicts when two processes try to modify the same entity simultaneously.

## How it works

EF Core tracks entity versioning via a concurrency token (e.g., `Version` property). When an entity is updated, EF Core checks if the database version matches the one in memory. If it doesn't, a concurrency exception is thrown, indicating a race condition occurred.

## How to run

1. Create a console app with EF Core.
2. Define an entity with a `Version` property (e.g., `int Version = 1`).
3. Add a `DbContext` with a `SaveChangesAsync` call.
4. Run two parallel tasks updating the same entity.
5. Observe the `DbUpdateConcurrencyException` when versions don’t match.

## Things to try

- Change the concurrency token to `string` or `DateTime`.
- Add a delay between updates to simulate race conditions.
- Modify the entity to use `ConcurrencyToken` attribute.
- Test with different update frequencies to see conflict rates.
