using Microsoft.Data.Sqlite;
using Microsoft.EntityFrameworkCore;

// Deliberately overlap the two reads, then save sequentially for a deterministic test.
// No shared DbContext, sleep, or concurrent SQLite connection access is necessary.
await RunCase("Plain version", useToken: false, bumpVersion: true, expectConflict: false);
await RunCase("Token without increment", useToken: true, bumpVersion: false, expectConflict: false);
await RunCase("Token with increment", useToken: true, bumpVersion: true, expectConflict: true);

static async Task RunCase(string label, bool useToken, bool bumpVersion, bool expectConflict)
{
    await using var connection = new SqliteConnection("Data Source=:memory:");
    await connection.OpenAsync();
    var options = new DbContextOptionsBuilder().UseSqlite(connection).Options;

    AppDbContext CreateContext() => useToken
        ? new TokenContext(options) : new AppDbContext(options);

    await using (var seed = CreateContext())
    {
        await seed.Database.EnsureCreatedAsync();
        seed.Products.Add(new Product { Id = 1, Name = "Original" });
        await seed.SaveChangesAsync();
    }

    await using var first = CreateContext();
    await using var second = CreateContext();
    var a = await first.Products.SingleAsync();
    var b = await second.Products.SingleAsync();

    a.Name = "First writer";
    b.Name = "Second writer";
    if (bumpVersion)
    {
        a.Version++;
        b.Version++;
    }

    await first.SaveChangesAsync();
    var conflict = false;
    try
    {
        await second.SaveChangesAsync();
    }
    catch (DbUpdateConcurrencyException ex)
    {
        conflict = true;
        var current = await ex.Entries.Single().GetDatabaseValuesAsync();
        Console.WriteLine($"Conflict: attempted '{b.Name}', stored '{current?[nameof(Product.Name)]}'");
        // Reject the stale update. A real app can show the latest data and ask
        // the user to reconcile edits; blindly retrying can overwrite valid work.
    }

    await using var verify = CreateContext();
    var saved = await verify.Products.SingleAsync();
    var expectedName = expectConflict ? "First writer" : "Second writer";
    var expectedVersion = bumpVersion ? 1 : 0;
    if (conflict != expectConflict || saved.Name != expectedName || saved.Version != expectedVersion)
        throw new InvalidOperationException($"Unexpected result in {label}");

    Console.WriteLine($"{label}: conflict={conflict}, persisted={saved.Name}, version={saved.Version}");
}

public class Product
{
    public int Id { get; set; }
    public string Name { get; set; } = "";
    public int Version { get; set; }
}

public class AppDbContext(DbContextOptions options) : DbContext(options)
{
    public DbSet<Product> Products => Set<Product>();
}

public sealed class TokenContext(DbContextOptions options) : AppDbContext(options)
{
    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.Entity<Product>()
            .Property(p => p.Version)
            .IsConcurrencyToken();
    }
}
