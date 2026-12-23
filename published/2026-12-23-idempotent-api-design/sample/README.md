<!-- Generated draft: not yet verified. Review and run before publication. -->

## What this demonstrates

This implementation demonstrates idempotent API design using a Python-based order management system. It ensures that repeated calls to `create_order` or `process_order` with the same `order_id` produce the same result without side effects.

## How it works

The API uses a unique `order_id` (UUID) to identify orders. On creation, it checks if an order with the same ID already exists and is pending. If so, it returns failure without creating a new record. On processing, it verifies the order exists and is not already processed. If so, it updates status and marks as processed. Database constraints and transactions ensure consistency.

## How to run

```bash
pip install sqlalchemy sqlalchemy-utils pytest python-dotenv
python order_api.py
```

## Things to try

- Call `create_order` twice with the same ID.
- Call `process_order` after `create_order`, then again.
- Modify `status` field to allow partial updates.

**Review blocker**: No database schema or data persistence setup is provided. Requires a real database or file system for production use. Missing `requirements.txt` with exact versions.
