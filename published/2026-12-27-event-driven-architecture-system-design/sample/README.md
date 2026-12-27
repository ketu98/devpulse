<!-- Generated draft: not yet verified. Review and run before publication. -->

## What this demonstrates

A minimal Python POC of Event-Driven Architecture (EDA) using in-memory event bus and thread-safe state updates. It demonstrates concurrent updates to shared data with conflict detection via event ordering—only the last event is applied.

## How it works

- `EventBus` manages a thread-safe queue of events using `queue.Queue` and `threading.Lock`.
- `subscribe` spawns a daemon thread that listens for events and invokes callbacks.
- `simulate_concurrent_updates` runs two threads updating the same key (`"count"`) via events.
- The last event (with value 15) overwrites the earlier one, simulating conflict resolution.

## How to run

```bash
python event_driven_poc.py
```

## Things to try

- Modify `payload` to include more keys or nested data.
- Add a `conflict_resolution` callback to handle merge logic.
- Introduce a delay in one thread to observe event ordering.

**SDK**: Python standard library  
**Dependency versions**: No external dependencies  
**Review blocker**: Requires Python 3.7+; no setup beyond standard installation.  
**Note**: No external SDKs or APIs used. All components are standard library.
