"""
Flask Web Application for Order Status Chat Interface
"""

from flask import Flask, render_template, request, jsonify, session
from enhanced_agent import EnhancedOrderAgent
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")

# Initialize agent (use Ollama by default, can be changed)
USE_OLLAMA = os.getenv("USE_OLLAMA", "true").lower() == "true"
agent = EnhancedOrderAgent(use_ollama=USE_OLLAMA)

@app.route("/")
def index():
    """Main chat interface"""
    return render_template("chat.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    """Handle chat messages"""
    try:
        data = request.json
        message = data.get("message", "").strip()
        account_number = data.get("account_number", "").strip().upper()
        
        if not message:
            return jsonify({"error": "Message is required"}), 400
        
        # Initialize session if needed
        if "account_number" not in session and account_number:
            session["account_number"] = account_number
        elif "account_number" in session:
            account_number = session["account_number"]
        
        response_text = ""
        
        # Handle account number input
        if account_number and not session.get("welcome_sent"):
            # Generate welcome message
            welcome_msg = agent.generate_welcome_message(account_number)
            session["welcome_sent"] = True
            
            # Get last 4 orders
            orders = agent.get_last_4_orders(account_number)
            orders_list = agent.format_orders_list(orders)
            
            response_text = f"{welcome_msg}\n\n{orders_list}"
        
        # Handle order ID queries
        elif any(keyword in message.upper() for keyword in ["ORD-", "ORDER"]):
            # Extract order ID
            import re
            order_match = re.search(r'ORD-\d+', message.upper())
            if order_match:
                order_id = order_match.group()
                order_data = agent.get_order_details(order_id)
                if order_data:
                    response_text = agent.format_order_details(order_data)
                else:
                    response_text = f"Sorry, I couldn't find order {order_id}. Please check the order ID and try again."
            else:
                # General query about orders
                if account_number:
                    account_data = agent.fetch_account_data(account_number)
                    context = json.dumps(account_data, indent=2) if account_data else ""
                    response_text = agent.query(message, account_number, context)
                else:
                    response_text = "Please provide your account number first."
        
        # Handle general queries
        else:
            if account_number:
                account_data = agent.fetch_account_data(account_number)
                context = json.dumps(account_data, indent=2) if account_data else ""
                response_text = agent.query(message, account_number, context)
            else:
                # Check if message contains account number
                import re
                acc_match = re.search(r'ACC\d+', message.upper())
                if acc_match:
                    account_number = acc_match.group()
                    session["account_number"] = account_number
                    session["welcome_sent"] = False
                    # Recursive call to handle welcome
                    return chat()
                else:
                    response_text = "Please provide your account number (e.g., ACC001) to get started."
        
        return jsonify({
            "response": response_text,
            "account_number": account_number
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/set-account", methods=["POST"])
def set_account():
    """Set account number in session"""
    try:
        data = request.json
        account_number = data.get("account_number", "").strip().upper()
        
        if not account_number:
            return jsonify({"error": "Account number is required"}), 400
        
        # Verify account exists
        account_data = agent.fetch_account_data(account_number)
        if not account_data:
            return jsonify({"error": f"Account {account_number} not found"}), 404
        
        session["account_number"] = account_number
        session["welcome_sent"] = False
        
        welcome_msg = agent.generate_welcome_message(account_number)
        orders = agent.get_last_4_orders(account_number)
        orders_list = agent.format_orders_list(orders)
        
        return jsonify({
            "success": True,
            "welcome_message": welcome_msg,
            "orders_list": orders_list,
            "account_number": account_number
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/get-orders", methods=["GET"])
def get_orders():
    """Get orders for current account"""
    try:
        account_number = session.get("account_number")
        if not account_number:
            return jsonify({"error": "No account number in session"}), 400
        
        orders = agent.get_last_4_orders(account_number)
        return jsonify({
            "account_number": account_number,
            "orders": orders
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/get-order/<order_id>", methods=["GET"])
def get_order(order_id):
    """Get specific order details"""
    try:
        order_data = agent.get_order_details(order_id)
        if not order_data:
            return jsonify({"error": f"Order {order_id} not found"}), 404
        
        return jsonify(order_data)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/reset", methods=["POST"])
def reset():
    """Reset session"""
    session.clear()
    return jsonify({"success": True})

if __name__ == "__main__":
    # Check if order API is running
    import requests
    try:
        response = requests.get("http://localhost:8000/", timeout=2)
        print("✓ Order API is running")
    except:
        print("⚠ Warning: Order API might not be running on http://localhost:8000")
        print("  Please start it with: python order_api.py")
    
    print("\n" + "=" * 60)
    print("Order Status Chat Application")
    print("=" * 60)
    print(f"Using: {'Ollama (priyankit_model)' if USE_OLLAMA else 'OpenAI'}")
    print("=" * 60)
    print("\nStarting Flask server...")
    print("Open your browser to: http://localhost:5000")
    print("\nPress Ctrl+C to stop\n")
    
    app.run(debug=True, host="0.0.0.0", port=5000)

