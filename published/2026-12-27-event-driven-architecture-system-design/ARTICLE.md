# Event Driven Architecture: Building Scalable and Decoupled Systems

**Topic:** Event Driven Architecture  
**Category:** system-design

# Event Driven Architecture: Building Scalable and Decoupled Systems

This mini-POC demonstrates a minimal implementation of event-driven updates using only standard Python libraries. It focuses on the core mechanics of publishing and subscribing to events in a concurrent environment, without any external dependencies.

The code defines a simple `Event` dataclass to carry event types and payloads. An `EventBus` class uses a thread-safe `Queue` to store events and manages subscriptions via background threads. When a callback is registered, a new thread starts listening to the queue, processing events one at a time. This setup allows multiple processes to publish updates independently, and subscribers to react to them in real time.

The `simulate_concurrent_updates` function runs two threads updating the same data key (`"count"`) via events. Each thread publishes an event with a different value. The event bus routes both events to a handler, which updates a shared in-memory data dictionary. The POC assumes that the last event wins — a basic form of conflict resolution — though no actual conflict detection or resolution logic is implemented beyond this.

This implementation shows how event-driven systems can decouple producers and consumers. The data state is not directly mutated by the publishers; instead, updates are delivered via events, and consumers decide how to apply them. In this case, the handler directly updates the shared state, which is a simplified version of what might happen in a real system.

## What I learned  
I learned how to build a minimal, thread-safe event bus using only standard libraries. The design avoids complexity like message brokers or persistence, focusing on the core pattern: event publication, subscription, and delivery. I also saw how concurrency can be managed with thread-local event processing, and how state updates can be routed through events rather than direct access.

## Key Takeaways  
- Event-driven systems decouple event producers from consumers, enabling independent scaling.  
- A simple in-memory event bus can be built with basic concurrency primitives.  
- Conflict resolution is not automatic — it must be explicitly handled in the application logic.  
- Real-world systems require persistence, delivery guarantees, and message validation, which this POC omits.  
- The pattern works at a low level, but correctness and reliability depend on careful design of the event flow and state handling.  

This is a foundational sketch — not a production-ready system — but it illustrates the practical mechanics of event-driven updates in a real codebase. It’s useful for understanding how such systems can be built incrementally, with clear boundaries between event flow and state management.
