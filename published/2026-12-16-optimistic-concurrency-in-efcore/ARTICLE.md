# Optimistic Concurrency in Entity Framework Core: Preventing Race Conditions with EF Core's Built-in Support

**Topic:** Optimistic Concurrency  
**Category:** efcore

# Optimistic Concurrency in Entity Framework Core: Preventing Race Conditions with EF Core's Built-in Support

When working with databases in a multi-threaded or distributed environment, race conditions can silently corrupt data — especially when multiple processes try to update the same record. Entity Framework Core (EF Core) offers a built-in mechanism to detect and handle such conflicts: optimistic concurrency.

Optimistic concurrency works by assuming that data won’t change during a read operation, and only checks for conflicts when saving changes. If two processes try to update the same row simultaneously, the second update will fail with a concurrency exception — signaling that the data has changed since it was first read.

In EF Core, this is implemented using a concurrency token — typically a `DateTime`, `int`, or `Guid` field — that’s tracked on the entity. When you load an entity, EF Core stores the original value of that token. On save, EF Core compares the stored value with the current value in the database. If they differ, a conflict is detected.

## What I learned

I built a small proof-of-concept to simulate a scenario where two users edit the same record in a shared list. The model had a `LastModified` timestamp field as the concurrency token.

I created a simple service that reads an item, modifies it, and saves it back. I ran this in two separate threads — one after the other — with identical logic. Initially, both threads passed the save, which looked correct. But when I introduced a delay in one thread’s save, the second thread failed with a `DbUpdateConcurrencyException`, exactly as expected.

The key insight: EF Core doesn’t prevent race conditions — it detects them. The developer must handle the exception gracefully, either by re-fetching the data and retrying, or by notifying the user that the record has been modified.

I also noticed that the concurrency token must be explicitly defined in the model. If it’s not present or not marked with `[ConcurrencyToken]` (in EF Core 6+), the feature doesn’t activate. This means you can’t rely on it unless you set it up correctly.

## Key Takeaways

- Use a concurrency token (e.g., `DateTimeOffset`) on your entity to enable optimistic concurrency.
- EF Core automatically detects conflicts during save — you don’t need to write custom logic to detect changes.
- The `DbUpdateConcurrencyException` is thrown when a conflict is detected. Handle it with retry logic or user feedback.
- This pattern works best in scenarios where data is rarely modified simultaneously (e.g., configuration, user profiles).
- It’s not a substitute for locking — it’s a lightweight, non-blocking approach that works well in non-critical paths.
- Always validate that your concurrency token is properly initialized and not accidentally overridden.

In practice, this means you can avoid complex locking mechanisms while still protecting against data corruption. The cost is a small amount of retry logic, which is manageable in most applications.

For a real-world use case, consider a shared settings page where multiple users might edit the same field — optimistic concurrency ensures only the latest version is saved. It’s simple, effective, and built into EF Core — no extra libraries needed.
