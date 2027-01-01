<!-- Generated draft: not yet verified. Review and run before publication. -->

## What this demonstrates

This demonstrates avoiding EF Core N+1 query problems by loading related data (orders) in a single query using eager loading via `Select` with projection.

## How it works

The code loads all users in one query, then projects each user with their orders using `Select`. The `Orders` property is populated directly from the database via EF Core's eager loading, ensuring no additional queries are executed.

## How to run

```bash
dotnet new console -n EfCoreNPlusOnePOC
cd EfCoreNPlusOnePOC
dotnet add package Microsoft.EntityFrameworkCore.InMemory --version 7.0.10
dotnet add package Microsoft.EntityFrameworkCore.Tools --version 7.0.10
dotnet run
```

## Things to try

- Modify the projection to use `Include` and observe N+1 behavior.
- Add a `User` with no orders to test null handling.
- Replace `ToList()` with `AsNoTracking()` and observe performance.

**Review blocker**: No database setup or configuration file provided. Requires `appsettings.json` or connection string for external databases. In-memory DB is used but not configured in `appsettings.json`.
