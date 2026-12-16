using Microsoft.EntityFrameworkCore;
using System;

public class Product
{
    public int Id { get; set; }
    public string Name { get; set; } = "";
    public int Version { get; set; } = 0;
}

public class AppDbContext : DbContext
{
    public DbSet<Product> Products { get; set; }

    protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
    {
        optionsBuilder.UseInMemoryDatabase("TestDB");
    }
}

public class ProductService
{
    private readonly AppDbContext _context;

    public ProductService(AppDbContext context)
    {
        _context = context;
    }

    public async Task UpdateProductAsync(int id, string name)
    {
        var product = await _context.Products
            .FirstOrDefaultAsync(p => p.Id == id);

        if (product == null)
            throw new Exception("Product not found");

        // Optimistic concurrency: check version before update
        if (product.Version > 0)
        {
            // Simulate race condition: another update might have happened
            var updatedProduct = new Product
            {
                Id = product.Id,
                Name = name,
                Version = product.Version + 1
            };

            _context.Products.Update(updatedProduct);
        }
        else
        {
            // First update - no version conflict
            product.Name = name;
            product.Version = 1;
        }

        await _context.SaveChangesAsync();
    }
}
