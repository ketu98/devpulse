# Optimistic concurrency in EF Core

A deterministic, self-checking console POC using EF Core 10.0.16 and a SQLite in-memory relational database. Two independent contexts read the same row before either saves. The connection remains open for the case's lifetime, and saves occur sequentially; this isolates stale-write detection from SQLite locking and thread scheduling.

## Run

Install the .NET 10 SDK, then from this folder:

```bash
dotnet run --project OptimisticConcurrency.csproj
```

Expected results (the program throws and exits nonzero if any assertion fails):

| Scenario | Conflict? | Persisted name | Version |
|---|---|---|---|
| Plain integer, both writers increment | No | Second writer | 1 |
| Configured token, neither increments | No | Second writer | 0 |
| Configured token, both increment | Yes | First writer | 1 |

## Why it works

With `IsConcurrencyToken()`, EF Core includes the originally read version in the update predicate. If the first writer changes the version, the stale second update affects zero rows and throws `DbUpdateConcurrencyException`. An application-managed token must be updated by **every relevant writer**. SQLite does not automatically generate SQL Server-style `rowversion` values.

The demonstration logs and rejects the stale write. In a real service, reload and reconcile the competing data, or return a conflict to the caller. Do not blindly retry or share contexts across threads.

See [Microsoft's EF Core concurrency guide](https://learn.microsoft.com/en-us/ef/core/saving/concurrency).
