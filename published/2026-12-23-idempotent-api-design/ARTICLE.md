# Designing Idempotent APIs for Reliable System Behavior

**Topic:** Idempotent API Design  
**Category:** system-design

# Designing Idempotent APIs for Reliable System Behavior

In a practical setting, idempotency in APIs means that making the same request multiple times has the same effect as making it once. The sample code implements this by using a unique `order_id` as a key to track whether an order has already been processed.

The `create_order` function checks if an order with a given `order_id` already exists in the database. If it does and is marked as processed, it returns `False` immediately. If it exists but is still pending, it also returns `False`, preventing duplicate creation. Only if no order exists does it create a new one. This ensures that the same `order_id` cannot trigger multiple creation events.

The `process_order` function similarly checks if an order exists and whether it has already been processed. If so, it returns `False`. Otherwise, it updates the status and marks it as processed. The use of a `processed` flag acts as a state guard—once set, the operation is considered complete.

Both functions use a database session with proper rollback on error, ensuring that partial state changes don’t persist. The test case verifies that a successful creation leads to a successful processing, and that a second processing attempt fails—this is the core idempotency behavior.

This is a minimal POC: it uses SQLite in-memory, which is fine for demonstration but not suitable for production. The design relies on the `order_id` being unique and stable across requests. It doesn’t validate input, handle timeouts, or support retries—those would require additional layers.

The implementation avoids side effects by not modifying data unless the request is truly first-time. It’s simple and works in a basic ORM setup, which makes it useful for learning or small-scale services.

## What I learned  
Idempotency doesn’t require complex patterns—just a clear state flag and a unique identifier. The key is that the API must not allow duplicate effects, even if the same request is sent multiple times.

## Key Takeaways  
- Use a unique identifier (like `order_id`) to track request state.  
- Add a processed flag to prevent repeated processing.  
- Always wrap database operations in transactions with rollback on error.  
- Idempotency is about consistency, not performance—focus on correctness over speed.  
- In practice, this pattern scales well for simple workflows but needs more robustness (e.g., retry logic, error logging) in production.
