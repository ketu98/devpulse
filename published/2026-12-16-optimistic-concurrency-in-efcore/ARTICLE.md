# Optimistic concurrency in Entity Framework Core

**Topic:** Optimistic Concurrency  
**Category:** efcore

When two independent requests read the same row and later update it, an unconditional update can overwrite the earlier writer's changes. EF Core supports optimistic concurrency to detect such stale updates at save time, without holding an application-level lock throughout the read-edit-save cycle.

## What the POC demonstrates

The accompanying [SQLite sample](sample/) uses two independent DbContext instances that load the same product before either saves. It compares three cases: a plain integer version that both writers increment, a configured token that neither writer increments, and a configured token that both writers increment. Each case checks the final stored value and whether the second save throws.

A property named Version is not automatically a concurrency token. Configure it explicitly:

```csharp
modelBuilder.Entity<Product>()
    .Property(p => p.Version)
    .IsConcurrencyToken();
```

For an application-managed integer, increment the tracked entity's Version before saving each relevant change. EF Core remembers the original token value and includes it alongside the row identifier in the update predicate. Conceptually:

```sql
UPDATE Products SET Name = @name, Version = @newVersion
WHERE Id = @id AND Version = @originalVersion;
```

If the first writer changes the version, the second writer's original token no longer matches. EF Core detects that no row was updated and raises DbUpdateConcurrencyException. If the token never changes, both updates can match the same predicate and the second save can overwrite the first.

## Handling conflicts

Rejecting the stale update, logging the conflict and returning an appropriate response (such as HTTP 409 for an API) is one option. Alternatively, reload the current state, reconcile the intended changes and retry where business rules make that safe. A blind retry can still overwrite legitimate work.

SQL Server also supports a database-generated rowversion configured with IsRowVersion() or [Timestamp]. SQLite has no equivalent native automatically updated token, so the sample manages its integer explicitly.

## Key takeaways

- Optimistic concurrency detects stale writes for properly protected entities; it does not eliminate all race conditions or replace transactions and database constraints.
- All relevant writers must participate in token maintenance when using application-managed versioning.
- Do not share a DbContext across concurrent operations.
- Conflicts are detected at save time; the application chooses how to resolve them.

**Correction:** The original sample incremented a plain integer but did not configure it as a concurrency token, and did not actually reproduce competing saves. The replacement provides a complete console project and explicit assertions.

Reference: [Handling Concurrency Conflicts — EF Core](https://learn.microsoft.com/en-us/ef/core/saving/concurrency).
