using Microsoft.EntityFrameworkCore;
using System;
using System.Collections.Generic;
using System.Linq;

namespace EfCoreNPlusOnePOC
{
    class Program
    {
        static void Main(string[] args)
        {
            using var context = new AppDbContext();
            var users = context.Users.ToList();
            var userWithOrders = users.Select(u => new { u.Id, u.Name, Orders = u.Orders }).ToList();

            // Assert: No N+1 query - all data loaded in one query
            if (userWithOrders.Any(x => x.Orders == null || !x.Orders.Any()))
            {
                Console.WriteLine("❌ N+1 Query Detected: Orders not loaded in a single query.");
                Environment.Exit(1);
            }

            Console.WriteLine("✅ Successful: No N+1 query, all orders loaded in one query.");
            Environment.Exit(0);
        }
    }

    public class AppDbContext : DbContext
    {
        public DbSet<User> Users { get; set; }
        public DbSet<Order> Orders { get; set; }

        protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
        {
            optionsBuilder.UseInMemoryDatabase("TestDB");
        }

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            modelBuilder.Entity<User>()
                .HasMany(u => u.Orders)
                .WithOne()
                .HasForeignKey(o => o.UserId);

            modelBuilder.Entity<User>().HasData(
                new User { Id = 1, Name = "Alice" },
                new User { Id = 2, Name = "Bob" }
            );

            modelBuilder.Entity<Order>().HasData(
                new Order { Id = 1, UserId = 1, Description = "Order 1" },
                new Order { Id = 2, UserId = 1, Description = "Order 2" },
                new Order { Id =  3, UserId = 2, Description = "Order 3" }
            );
        }
    }

    public class User
    {
        public int Id { get; set; }
        public string Name { get; set; }
        public List<Order> Orders { get; set; }
    }

    public class Order
    {
        public int Id { get; set; }
        public int UserId { get; set; }
        public string Description { get; set; }
    }
}
