# EF Core transactions

Run with .NET 10: `dotnet run --project Sample.csproj`. The SQLite database is private and in memory. The program asserts that insufficient stock rolls back the inserted order and leaves inventory unchanged, then confirms that ordering the exact remaining amount commits both changes. No external database is deleted.
