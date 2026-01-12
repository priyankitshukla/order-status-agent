"""
REST API Service for Order Data
Provides endpoints to fetch order information by account number
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, Optional, List
import json

app = FastAPI(title="Order Status API", version="1.0.0")

# Enable CORS for web UI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Extended mock data with more orders per account
ORDER_DATA = {
    "ACC001": {
        "account_number": "ACC001",
        "customer_name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+1-555-0101",
        "orders": [
            {
                "order_id": "ORD-2024-001",
                "status": "Delivered",
                "items": ["Laptop", "Mouse", "Keyboard"],
                "order_date": "2024-01-15",
                "delivery_date": "2024-01-20",
                "total_amount": 1250.00,
                "tracking_number": "TRK001234567",
                "delivery_address": "123 Main Street, Apt 4B, New York, NY 10001"
            },
            {
                "order_id": "ORD-2024-005",
                "status": "In Transit",
                "items": ["Monitor", "Webcam"],
                "order_date": "2024-02-10",
                "estimated_delivery": "2024-02-18",
                "total_amount": 450.00,
                "tracking_number": "TRK001234568",
                "current_location": "Distribution Center - Chicago",
                "delivery_address": "123 Main Street, Apt 4B, New York, NY 10001"
            },
            {
                "order_id": "ORD-2024-009",
                "status": "Processing",
                "items": ["USB Hub", "HDMI Cable"],
                "order_date": "2024-02-15",
                "estimated_delivery": "2024-02-22",
                "total_amount": 75.00,
                "delivery_address": "123 Main Street, Apt 4B, New York, NY 10001"
            },
            {
                "order_id": "ORD-2024-010",
                "status": "Shipped",
                "items": ["Wireless Mouse", "Keyboard Stand"],
                "order_date": "2024-02-12",
                "shipped_date": "2024-02-14",
                "estimated_delivery": "2024-02-19",
                "total_amount": 120.00,
                "tracking_number": "TRK001234569",
                "delivery_address": "123 Main Street, Apt 4B, New York, NY 10001"
            },
            {
                "order_id": "ORD-2023-095",
                "status": "Delivered",
                "items": ["Desk Lamp", "Cable Organizer"],
                "order_date": "2023-12-20",
                "delivery_date": "2023-12-28",
                "total_amount": 85.00,
                "delivery_address": "123 Main Street, Apt 4B, New York, NY 10001"
            }
        ]
    },
    "ACC002": {
        "account_number": "ACC002",
        "customer_name": "Jane Smith",
        "email": "jane.smith@example.com",
        "phone": "+1-555-0102",
        "orders": [
            {
                "order_id": "ORD-2024-002",
                "status": "Processing",
                "items": ["Headphones", "USB Cable"],
                "order_date": "2024-02-05",
                "estimated_delivery": "2024-02-15",
                "total_amount": 150.00,
                "delivery_address": "456 Oak Avenue, Suite 200, Los Angeles, CA 90001"
            },
            {
                "order_id": "ORD-2024-003",
                "status": "Delivered",
                "items": ["Smartphone Case"],
                "order_date": "2024-01-20",
                "delivery_date": "2024-01-25",
                "total_amount": 25.00,
                "delivery_address": "456 Oak Avenue, Suite 200, Los Angeles, CA 90001"
            },
            {
                "order_id": "ORD-2024-011",
                "status": "Pending",
                "items": ["Screen Protector", "Phone Stand"],
                "order_date": "2024-02-16",
                "estimated_delivery": "2024-02-23",
                "total_amount": 45.00,
                "delivery_address": "456 Oak Avenue, Suite 200, Los Angeles, CA 90001"
            },
            {
                "order_id": "ORD-2024-012",
                "status": "In Transit",
                "items": ["Wireless Charger", "Car Mount"],
                "order_date": "2024-02-08",
                "estimated_delivery": "2024-02-16",
                "total_amount": 90.00,
                "tracking_number": "TRK001234570",
                "delivery_address": "456 Oak Avenue, Suite 200, Los Angeles, CA 90001"
            }
        ]
    },
    "ACC003": {
        "account_number": "ACC003",
        "customer_name": "Bob Johnson",
        "email": "bob.johnson@example.com",
        "phone": "+1-555-0103",
        "orders": [
            {
                "order_id": "ORD-2024-004",
                "status": "Pending",
                "items": ["Tablet", "Stylus"],
                "order_date": "2024-02-12",
                "estimated_delivery": "2024-02-20",
                "total_amount": 550.00,
                "delivery_address": "789 Pine Road, Unit 5, Chicago, IL 60601"
            },
            {
                "order_id": "ORD-2024-013",
                "status": "Shipped",
                "items": ["Tablet Case", "Screen Protector"],
                "order_date": "2024-02-10",
                "shipped_date": "2024-02-13",
                "estimated_delivery": "2024-02-18",
                "total_amount": 60.00,
                "tracking_number": "TRK001234571",
                "delivery_address": "789 Pine Road, Unit 5, Chicago, IL 60601"
            },
            {
                "order_id": "ORD-2024-014",
                "status": "Delivered",
                "items": ["USB-C Cable", "Power Adapter"],
                "order_date": "2024-01-25",
                "delivery_date": "2024-02-01",
                "total_amount": 35.00,
                "delivery_address": "789 Pine Road, Unit 5, Chicago, IL 60601"
            },
            {
                "order_id": "ORD-2024-015",
                "status": "Processing",
                "items": ["Bluetooth Speaker"],
                "order_date": "2024-02-17",
                "estimated_delivery": "2024-02-24",
                "total_amount": 120.00,
                "delivery_address": "789 Pine Road, Unit 5, Chicago, IL 60601"
            }
        ]
    },
    "ACC004": {
        "account_number": "ACC004",
        "customer_name": "Alice Williams",
        "email": "alice.williams@example.com",
        "phone": "+1-555-0104",
        "orders": [
            {
                "order_id": "ORD-2024-006",
                "status": "Delivered",
                "items": ["Gaming Mouse", "Mouse Pad"],
                "order_date": "2024-01-30",
                "delivery_date": "2024-02-05",
                "total_amount": 95.00,
                "delivery_address": "321 Elm Street, Floor 3, Houston, TX 77001"
            },
            {
                "order_id": "ORD-2024-007",
                "status": "Cancelled",
                "items": ["Wireless Charger"],
                "order_date": "2024-02-01",
                "cancellation_date": "2024-02-03",
                "total_amount": 40.00,
                "refund_status": "Processed",
                "delivery_address": "321 Elm Street, Floor 3, Houston, TX 77001"
            },
            {
                "order_id": "ORD-2024-016",
                "status": "In Transit",
                "items": ["Mechanical Keyboard", "Keycap Set"],
                "order_date": "2024-02-11",
                "estimated_delivery": "2024-02-18",
                "total_amount": 180.00,
                "tracking_number": "TRK001234572",
                "delivery_address": "321 Elm Street, Floor 3, Houston, TX 77001"
            },
            {
                "order_id": "ORD-2024-017",
                "status": "Shipped",
                "items": ["Desk Mat", "Monitor Stand"],
                "order_date": "2024-02-13",
                "shipped_date": "2024-02-15",
                "estimated_delivery": "2024-02-20",
                "total_amount": 110.00,
                "tracking_number": "TRK001234573",
                "delivery_address": "321 Elm Street, Floor 3, Houston, TX 77001"
            }
        ]
    },
    "ACC005": {
        "account_number": "ACC005",
        "customer_name": "Charlie Brown",
        "email": "charlie.brown@example.com",
        "phone": "+1-555-0105",
        "orders": [
            {
                "order_id": "ORD-2024-008",
                "status": "Shipped",
                "items": ["Mechanical Keyboard", "Keycap Set"],
                "order_date": "2024-02-08",
                "shipped_date": "2024-02-11",
                "estimated_delivery": "2024-02-16",
                "total_amount": 200.00,
                "tracking_number": "TRK001234574",
                "delivery_address": "555 Maple Drive, Apartment 12, Seattle, WA 98101"
            },
            {
                "order_id": "ORD-2024-018",
                "status": "Delivered",
                "items": ["Webcam", "Microphone"],
                "order_date": "2024-01-28",
                "delivery_date": "2024-02-04",
                "total_amount": 160.00,
                "delivery_address": "555 Maple Drive, Apartment 12, Seattle, WA 98101"
            },
            {
                "order_id": "ORD-2024-019",
                "status": "Processing",
                "items": ["Ring Light", "Tripod"],
                "order_date": "2024-02-14",
                "estimated_delivery": "2024-02-21",
                "total_amount": 140.00,
                "delivery_address": "555 Maple Drive, Apartment 12, Seattle, WA 98101"
            },
            {
                "order_id": "ORD-2024-020",
                "status": "Pending",
                "items": ["Green Screen", "LED Strip"],
                "order_date": "2024-02-18",
                "estimated_delivery": "2024-02-25",
                "total_amount": 220.00,
                "delivery_address": "555 Maple Drive, Apartment 12, Seattle, WA 98101"
            }
        ]
    }
}


@app.get("/")
def root():
    """Root endpoint"""
    return {"message": "Order Status API", "version": "1.0.0"}


@app.get("/api/account/{account_number}")
def get_account_info(account_number: str):
    """
    Get account information and all orders for a given account number.
    
    Args:
        account_number: Account number (e.g., ACC001)
    
    Returns:
        Account information with orders
    """
    account_number = account_number.upper().strip()
    if account_number not in ORDER_DATA:
        raise HTTPException(status_code=404, detail=f"Account {account_number} not found")
    
    return ORDER_DATA[account_number]


@app.get("/api/account/{account_number}/orders")
def get_account_orders(account_number: str, limit: Optional[int] = None):
    """
    Get orders for a given account number.
    
    Args:
        account_number: Account number (e.g., ACC001)
        limit: Optional limit on number of orders to return (default: all)
    
    Returns:
        List of orders
    """
    account_number = account_number.upper().strip()
    if account_number not in ORDER_DATA:
        raise HTTPException(status_code=404, detail=f"Account {account_number} not found")
    
    orders = ORDER_DATA[account_number]["orders"]
    
    # Sort by order_date descending (most recent first)
    orders_sorted = sorted(orders, key=lambda x: x.get("order_date", ""), reverse=True)
    
    if limit:
        orders_sorted = orders_sorted[:limit]
    
    return {"account_number": account_number, "orders": orders_sorted}


@app.get("/api/order/{order_id}")
def get_order_details(order_id: str):
    """
    Get detailed information for a specific order.
    
    Args:
        order_id: Order ID (e.g., ORD-2024-001)
    
    Returns:
        Order details
    """
    order_id = order_id.upper().strip()
    
    for account_data in ORDER_DATA.values():
        for order in account_data["orders"]:
            if order["order_id"].upper() == order_id:
                return {
                    "order": order,
                    "account_number": account_data["account_number"],
                    "customer_name": account_data["customer_name"]
                }
    
    raise HTTPException(status_code=404, detail=f"Order {order_id} not found")


@app.get("/api/accounts")
def list_all_accounts():
    """Get list of all account numbers"""
    return {
        "accounts": [
            {
                "account_number": acc,
                "customer_name": data["customer_name"]
            }
            for acc, data in ORDER_DATA.items()
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

