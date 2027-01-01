# Avoiding EF Core N+1 Query Problems with Proper Loading Strategies

**Topic:** EF Core N+1 Query Problem  
**Category:** efcore

# Avoiding EF Core N+1 Query Problems with Proper Loading Strategies

In a minimal POC, I explored how EF Core handles navigation property loading when querying related entities. The sample code loads all users in a single query, then projects each user with their orders using LINQ. The key point is that the `Orders` collection is not fetched in a separate query — it’s included in the projection via `u.Orders`, which EF Core treats as a navigation property.

The actual implementation uses `context.Users.ToList()` to retrieve users, then applies a `Select` to project each user with their `Orders` list. Since the `Orders` property is part of the user entity and the relationship is defined via a foreign key (`UserId`), EF Core attempts to load the related orders during the initial query — **if** it can resolve the navigation property in a way that doesn’t trigger a new query.

In this case, the projection `new { u.Id, u.Name, Orders = u.Orders }` relies on EF Core’s ability to materialize the navigation property. If the `Orders` list is not already loaded (e.g., due to lazy loading or missing configuration), EF Core may still execute a separate query for each user’s orders — resulting in an N+1 scenario.

The POC checks whether any user has `null` or empty orders. If so, it logs an error. This is a simple validation — it doesn’t simulate performance or real-world data — but it demonstrates how a missing or improperly configured loading strategy can expose N+1 behavior.

## What I learned  
EF Core’s default behavior with navigation properties in LINQ projections is not guaranteed to load related data in a single query. The sample shows that without explicit loading strategies (like `Include` or `Load`), EF Core may fall back to executing a separate query per entity, especially when the projection doesn’t fully materialize the relationship. This means that even when the query appears to be a single `ToList()`, the actual database calls may still be split — and that’s what N+1 means.

## Key Takeaways  
- Do not assume that a simple `ToList()` with navigation properties automatically loads related data.  
- Always verify that related entities are loaded in a single query — especially in projections.  
- Use `Include()` when you need to load related data in a single query.  
- In projections, if you’re accessing navigation properties, ensure the relationship is properly configured and that EF Core knows how to resolve it.  
- A minimal POC can validate whether data is loaded as expected — but it doesn’t replace real-world testing or performance profiling.  

This is a practical reminder: just because you write a query that looks correct doesn’t mean it performs correctly. Proper loading strategies are essential for predictable and efficient data retrieval.
