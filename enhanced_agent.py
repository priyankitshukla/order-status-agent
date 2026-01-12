"""
Enhanced Order Status Agent
Supports both OpenAI and Ollama (priyankit_model)
Can fetch data from local REST API
"""

import os
import json
import requests
from typing import Dict, Optional, List
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class EnhancedOrderAgent:
    """Enhanced agent that works with both OpenAI and Ollama"""
    
    def __init__(
        self, 
        use_ollama: bool = True,
        ollama_model: str = "priyankit_model",
        openai_model: str = "gpt-4o-mini",
        api_base_url: str = "http://localhost:8000"
    ):
        """
        Initialize the Enhanced Order Agent.
        
        Args:
            use_ollama: If True, use Ollama; if False, use OpenAI
            ollama_model: Ollama model name (default: priyankit_model)
            openai_model: OpenAI model name (default: gpt-4o-mini)
            api_base_url: Base URL for order REST API
        """
        self.use_ollama = use_ollama
        self.api_base_url = api_base_url
        
        if use_ollama:
            self.client = OpenAI(
                base_url="http://localhost:11434/v1",
                api_key="ollama"
            )
            self.model = ollama_model
        else:
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY environment variable is required when using OpenAI")
            self.client = OpenAI(api_key=api_key)
            self.model = openai_model
    
    def fetch_account_data(self, account_number: str) -> Optional[Dict]:
        """
        Fetch account data from REST API.
        
        Args:
            account_number: Account number (e.g., ACC001)
        
        Returns:
            Account data dictionary or None if not found
        """
        try:
            response = requests.get(
                f"{self.api_base_url}/api/account/{account_number}",
                timeout=5
            )
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error fetching account data: {e}")
            return None
    
    def get_last_4_orders(self, account_number: str) -> List[Dict]:
        """
        Get last 4 orders for an account.
        
        Args:
            account_number: Account number
        
        Returns:
            List of order dictionaries
        """
        try:
            response = requests.get(
                f"{self.api_base_url}/api/account/{account_number}/orders?limit=4",
                timeout=5
            )
            if response.status_code == 200:
                return response.json().get("orders", [])
            return []
        except Exception as e:
            print(f"Error fetching orders: {e}")
            return []
    
    def get_order_details(self, order_id: str) -> Optional[Dict]:
        """
        Get detailed information for a specific order.
        
        Args:
            order_id: Order ID (e.g., ORD-2024-001)
        
        Returns:
            Order details dictionary or None
        """
        try:
            response = requests.get(
                f"{self.api_base_url}/api/order/{order_id}",
                timeout=5
            )
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error fetching order details: {e}")
            return None
    
    def generate_welcome_message(self, account_number: str) -> str:
        """
        Generate welcome message for an account.
        
        Args:
            account_number: Account number
        
        Returns:
            Welcome message string
        """
        account_data = self.fetch_account_data(account_number)
        if not account_data:
            return f"Welcome! I couldn't find account {account_number}. Please check your account number."
        
        customer_name = account_data.get("customer_name", "Customer")
        # Extract title (Mr./Ms./Mrs.) - simple logic
        title = "Mr." if customer_name.split()[0] in ["John", "Bob", "Charlie"] else "Ms."
        
        return f"Welcome {title} {customer_name}! How can I assist you with your orders today?"
    
    def format_orders_list(self, orders: List[Dict]) -> str:
        """
        Format list of orders for display.
        
        Args:
            orders: List of order dictionaries
        
        Returns:
            Formatted string
        """
        if not orders:
            return "No orders found."
        
        formatted = "Here are your recent orders:\n\n"
        for idx, order in enumerate(orders, 1):
            status_emoji = {
                "Delivered": "✅",
                "Shipped": "🚚",
                "In Transit": "🚛",
                "Processing": "⏳",
                "Pending": "📋",
                "Cancelled": "❌"
            }.get(order.get("status", ""), "📦")
            
            formatted += f"{idx}. {status_emoji} **{order.get('order_id')}** - {order.get('status')}\n"
            formatted += f"   Items: {', '.join(order.get('items', []))}\n"
            formatted += f"   Order Date: {order.get('order_date')}\n"
            
            if order.get('estimated_delivery'):
                formatted += f"   Estimated Delivery: {order.get('estimated_delivery')}\n"
            elif order.get('delivery_date'):
                formatted += f"   Delivered: {order.get('delivery_date')}\n"
            
            formatted += f"   Total: ${order.get('total_amount', 0):.2f}\n\n"
        
        formatted += "\nYou can ask about any specific order by mentioning its order ID."
        return formatted
    
    def format_order_details(self, order_data: Dict) -> str:
        """
        Format detailed order information.
        
        Args:
            order_data: Order data dictionary from API
        
        Returns:
            Formatted string
        """
        order = order_data.get("order", {})
        customer_name = order_data.get("customer_name", "")
        order_id = order.get('order_id', '')
        
        status_emoji = {
            "Delivered": "✅",
            "Shipped": "🚚",
            "In Transit": "🚛",
            "Processing": "⏳",
            "Pending": "📋",
            "Cancelled": "❌"
        }.get(order.get("status", ""), "📦")
        
        # Start with order number prominently displayed
        formatted = f"{status_emoji} **Order Number: {order_id}**\n\n"
        formatted += f"**Status:** {order.get('status')}\n"
        formatted += f"**Customer:** {customer_name}\n"
        formatted += f"**Order Date:** {order.get('order_date')}\n"
        formatted += f"**Items:**\n"
        for item in order.get('items', []):
            formatted += f"  • {item}\n"
        formatted += f"**Total Amount:** ${order.get('total_amount', 0):.2f}\n\n"
        
        # Show expected delivery date prominently
        if order.get('delivery_date'):
            formatted += f"**Delivered On:** {order.get('delivery_date')}\n"
        elif order.get('estimated_delivery'):
            formatted += f"**Expected Delivery Date:** {order.get('estimated_delivery')}\n"
        elif order.get('shipped_date'):
            if order.get('estimated_delivery'):
                formatted += f"**Expected Delivery Date:** {order.get('estimated_delivery')}\n"
            formatted += f"**Shipped On:** {order.get('shipped_date')}\n"
        
        # Show delivery address
        delivery_address = order.get('delivery_address')
        if delivery_address:
            formatted += f"**Delivery Address:** {delivery_address}\n"
        else:
            formatted += f"**Delivery Address:** Not available\n"
        
        if order.get('tracking_number'):
            formatted += f"**Tracking Number:** {order.get('tracking_number')}\n"
        
        if order.get('current_location'):
            formatted += f"**Current Location:** {order.get('current_location')}\n"
        
        if order.get('cancellation_date'):
            formatted += f"**Cancelled On:** {order.get('cancellation_date')}\n"
            if order.get('refund_status'):
                formatted += f"**Refund Status:** {order.get('refund_status')}\n"
        
        return formatted
    
    def query(self, user_message: str, account_number: Optional[str] = None, context: Optional[str] = None) -> str:
        """
        Query the agent with a user message.
        
        Args:
            user_message: User's query
            account_number: Optional account number for context
            context: Optional additional context
        
        Returns:
            Agent's response
        """
        # Build system message
        system_message = """You are a helpful order status assistant. Provide clear, friendly, and professional responses about order statuses. Use the provided context to answer questions accurately."""
        
        # Build user message with context
        full_message = user_message
        if context:
            full_message = f"Context:\n{context}\n\nUser Query: {user_message}"
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": full_message}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"

