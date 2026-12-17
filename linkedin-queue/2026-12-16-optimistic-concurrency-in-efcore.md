⚙️ Optimistic concurrency in EF Core: a Version property alone does not detect stale writes.

The revised POC compares three cases using SQLite and two independent DbContext instances that read the same product before saving.

• An ordinary integer version does not enforce concurrency.
• IsConcurrencyToken() must be paired with token changes for application-managed tokens.
• Reject or reconcile a stale write when DbUpdateConcurrencyException occurs.

💻 Small POC

modelBuilder.Entity<Product>()
    .Property(p => p.Version)
    .IsConcurrencyToken();

// Increment the tracked entity's application-managed token.
product.Version++;
await context.SaveChangesAsync();

✅ Key takeaway

EF Core compares the original token in the update predicate. Optimistic concurrency detects protected stale writes; it does not prevent all race conditions.

📚 Reference

https://learn.microsoft.com/en-us/ef/core/saving/concurrency

🔗 Full runnable POC

https://github.com/ketu98/devpulse/tree/main/published/2026-12-16-optimistic-concurrency-in-efcore/sample

🏷️ #EntityFrameworkCore #DotNet #CSharp #BackendEngineering
