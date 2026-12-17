using Microsoft.Data.Sqlite;
using Microsoft.EntityFrameworkCore;

await using var connection = new SqliteConnection("Data Source=:memory:");
await connection.OpenAsync();
var options = new DbContextOptionsBuilder<Store>().UseSqlite(connection).Options;
await using (var db = new Store(options))
{
    await db.Database.EnsureCreatedAsync();
    db.Inventory.Add(new Stock { ProductId = 1, Quantity = 2 });
    await db.SaveChangesAsync();
}

async Task<bool> PlaceOrder(int productId, int quantity)
{
    if (quantity <= 0) throw new ArgumentOutOfRangeException(nameof(quantity));
    await using var db = new Store(options);
    await using var tx = await db.Database.BeginTransactionAsync();
    db.Orders.Add(new Order { ProductId = productId, Quantity = quantity });
    await db.SaveChangesAsync();
    var affected = await db.Inventory
        .Where(s => s.ProductId == productId && s.Quantity >= quantity)
        .ExecuteUpdateAsync(s => s.SetProperty(x => x.Quantity, x => x.Quantity - quantity));
    if (affected != 1)
    {
        await tx.RollbackAsync();
        return false;
    }
    await tx.CommitAsync();
    return true;
}

if (await PlaceOrder(1, 3)) throw new Exception("Insufficient inventory accepted");
await using (var verify = new Store(options))
{
    if (await verify.Orders.AnyAsync() || (await verify.Inventory.SingleAsync()).Quantity != 2)
        throw new Exception("Rollback failed");
}
if (!await PlaceOrder(1, 2)) throw new Exception("Exact stock should succeed");
await using (var verify = new Store(options))
{
    if (await verify.Orders.CountAsync() != 1 || (await verify.Inventory.SingleAsync()).Quantity != 0)
        throw new Exception("Commit failed");
}
Console.WriteLine("PASS: insufficient stock rolled back; exact stock committed.");

class Order { public int Id { get; set; } public int ProductId { get; set; } public int Quantity { get; set; } }
class Stock { public int ProductId { get; set; } public int Quantity { get; set; } }
class Store(DbContextOptions<Store> options) : DbContext(options)
{
    public DbSet<Order> Orders => Set<Order>();
    public DbSet<Stock> Inventory => Set<Stock>();
    protected override void OnModelCreating(ModelBuilder b) => b.Entity<Stock>().HasKey(x => x.ProductId);
}
