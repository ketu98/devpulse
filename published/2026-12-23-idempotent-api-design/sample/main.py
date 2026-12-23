# Required SDK and dependencies:
# - python-dotenv for environment variable loading (optional, for demo)
# - sqlalchemy (for ORM and database operations)
# - sqlalchemy-utils (for UUID generation)
# - pytest (for testing)

import uuid
from sqlalchemy import create_engine, Column, Integer, String, Boolean, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError
import pytest

Base = declarative_base()

class Order(Base):
    __tablename__ = 'orders'
    
    id = Column(Integer, primary_key=True)
    order_id = Column(String(36), unique=True, nullable=False)
    status = Column(String(20), default="pending")
    processed = Column(Boolean, default=False)

# In-memory SQLite for testing (not production)
engine = create_engine("sqlite:///orders.db", echo=False)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)

def create_order(order_id: str) -> bool:
    """Create an order with idempotency via order_id."""
    session = Session()
    try:
        # Check if order already exists
        existing = session.query(Order).filter(Order.order_id == order_id).first()
        if existing and existing.processed:
            print(f"Order {order_id} already processed.")
            return False
        if existing:
            print(f"Order {order_id} already exists (pending).")
            return False
        
        # Create new order
        new_order = Order(order_id=order_id, status="pending")
        session.add(new_order)
        session.commit()
        print(f"Order {order_id} created successfully.")
        return True
        
    except IntegrityError:
        session.rollback()
        print(f"Integrity error: Order {order_id} could not be created.")
        return False
    except Exception as e:
        session.rollback()
        print(f"Unexpected error: {e}")
        return False
    finally:
        session.close()

def process_order(order_id: str) -> bool:
    """Process an order with idempotency check."""
    session = Session()
    try:
        order = session.query(Order).filter(Order.order_id == order_id).first()
        if not order:
            print(f"Order {order_id} not found.")
            return False
        if order.processed:
            print(f"Order {order_id} already processed.")
            return False
        
        order.status = "processed"
        order.processed = True
        session.commit()
        print(f"Order {order_id} processed successfully.")
        return True
        
    except Exception as e:
        session.rollback()
        print(f"Error processing order {order_id}: {e}")
        return False
    finally:
        session.close()

def test_idempotency():
    order_id = str(uuid.uuid4())
    assert create_order(order_id), "Failed to create order"
    assert process_order(order_id), "Failed to process order"
    assert process_order(order_id) == False, "Should not process already processed order"

if __name__ == "__main__":
    test_idempotency()
