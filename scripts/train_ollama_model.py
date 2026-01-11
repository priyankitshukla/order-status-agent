"""
Script to train/create a fine-tuned Ollama model with order data
This creates training data and uses it to customize the model
"""

import json
import requests
import subprocess
import os

OLLAMA_BASE_URL = "http://localhost:11434"

def load_order_data():
    """Load order data from the API or file"""
    try:
        # Try to fetch from API
        response = requests.get("http://localhost:8000/api/accounts", timeout=2)
        if response.status_code == 200:
            accounts = response.json().get("accounts", [])
            order_data = {}
            for acc in accounts:
                acc_num = acc["account_number"]
                acc_response = requests.get(f"http://localhost:8000/api/account/{acc_num}", timeout=2)
                if acc_response.status_code == 200:
                    order_data[acc_num] = acc_response.json()
            return order_data
    except:
        pass
    
    # Fallback: Load from order_api.py structure
    # This would need to import, but for now we'll create training examples
    return None

def create_training_data():
    """Create training examples from order data"""
    training_examples = []
    
    # Example training data based on order patterns
    examples = [
        {
            "input": "What is my order status for account ACC001?",
            "output": "Welcome Mr. John Doe! Here are your recent orders:\n1. ORD-2024-001 - Delivered\n2. ORD-2024-005 - In Transit\n3. ORD-2024-009 - Processing\n4. ORD-2024-010 - Shipped"
        },
        {
            "input": "Show me details for order ORD-2024-001",
            "output": "Order ORD-2024-001 Details:\nStatus: Delivered\nItems: Laptop, Mouse, Keyboard\nOrder Date: 2024-01-15\nDelivery Date: 2024-01-20\nTotal: $1250.00"
        },
        {
            "input": "What orders are pending for ACC002?",
            "output": "For account ACC002 (Jane Smith), here are pending orders:\n- ORD-2024-011: Status - Pending, Items: Screen Protector, Phone Stand, Estimated Delivery: 2024-02-23"
        },
        {
            "input": "Tell me about my account ACC003",
            "output": "Welcome! Account ACC003 belongs to Bob Johnson. Your recent orders:\n1. ORD-2024-004 - Pending (Tablet, Stylus)\n2. ORD-2024-013 - Shipped (Tablet Case, Screen Protector)\n3. ORD-2024-014 - Delivered (USB-C Cable, Power Adapter)\n4. ORD-2024-015 - Processing (Bluetooth Speaker)"
        }
    ]
    
    return examples

def create_enhanced_modelfile():
    """Create an enhanced Modelfile with training data context"""
    
    # Get training examples
    training_data = create_training_data()
    
    # Create system prompt with examples
    system_prompt = """You are Priyankit Model, a specialized order status assistant trained on order management data.

Your capabilities:
1. Welcome customers by name based on account number
2. List and describe orders accurately
3. Provide detailed order status information
4. Answer questions about delivery dates, tracking, and order history

Training Data Context:
You have been trained on order data patterns including:
- Account numbers: ACC001, ACC002, ACC003, ACC004, ACC005
- Order statuses: Delivered, Shipped, In Transit, Processing, Pending, Cancelled
- Order details: Order IDs, items, dates, amounts, tracking numbers

Example Interactions:
"""
    
    # Add training examples to system prompt
    for i, example in enumerate(training_data[:3], 1):  # Use first 3 examples
        system_prompt += f"\nExample {i}:\nUser: {example['input']}\nAssistant: {example['output']}\n"
    
    system_prompt += """
When responding:
- Always fetch current data from the REST API when available
- Use the training patterns to format responses consistently
- Be friendly, professional, and accurate
- If data is not available, inform the user politely
"""
    
    modelfile_content = f"""FROM llama3.2

SYSTEM \"\"\"{system_prompt}\"\"\"

PARAMETER temperature 0.7
PARAMETER top_p 0.9
PARAMETER top_k 40
PARAMETER num_ctx 4096
"""
    
    return modelfile_content

def create_training_dataset_file():
    """Create a JSONL training dataset file for fine-tuning"""
    training_data = create_training_data()
    
    # Format for training (conversation format)
    dataset = []
    for example in training_data:
        dataset.append({
            "messages": [
                {"role": "system", "content": "You are a helpful order status assistant."},
                {"role": "user", "content": example["input"]},
                {"role": "assistant", "content": example["output"]}
            ]
        })
    
    # Save to file
    with open("training_data.jsonl", "w", encoding="utf-8") as f:
        for item in dataset:
            f.write(json.dumps(item) + "\n")
    
    print("✓ Training dataset created: training_data.jsonl")
    return "training_data.jsonl"

def create_model_with_training():
    """Create the model with training data embedded"""
    if not check_ollama_running():
        print("❌ Error: Ollama is not running!")
        print("Please start Ollama first: ollama serve")
        return False
    
    print("Creating training dataset...")
    dataset_file = create_training_dataset_file()
    
    print("\nCreating enhanced Modelfile with training context...")
    modelfile_content = create_enhanced_modelfile()
    
    with open("Modelfile", "w", encoding="utf-8") as f:
        f.write(modelfile_content)
    
    print("✓ Modelfile created with training context")
    
    # Create model
    try:
        print("\nCreating model 'priyankit_model' with training data...")
        result = subprocess.run(
            ["ollama", "create", "priyankit_model", "-f", "Modelfile"],
            capture_output=True,
            text=True,
            check=True
        )
        print("✓ Model 'priyankit_model' created successfully!")
        print(f"\nNote: This model uses system prompts with training examples.")
        print("For true fine-tuning, you would need to use Ollama's fine-tuning API")
        print("or export the model and use external fine-tuning tools.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error creating model: {e.stderr}")
        return False
    except FileNotFoundError:
        print("❌ Error: 'ollama' command not found!")
        return False

def check_ollama_running():
    """Check if Ollama is running"""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        return response.status_code == 200
    except:
        return False

def main():
    print("=" * 60)
    print("Ollama Model Training Script")
    print("Creating: priyankit_model (with training data)")
    print("=" * 60)
    print()
    
    if create_model_with_training():
        print("\n" + "=" * 60)
        print("Training Complete!")
        print("=" * 60)
        print("\nThe model has been created with:")
        print("  ✓ System prompts with training examples")
        print("  ✓ Order data patterns embedded")
        print("  ✓ Training dataset saved to training_data.jsonl")
        print("\nNote: For production, consider:")
        print("  - Using Ollama's fine-tuning API (when available)")
        print("  - Creating embeddings for order data")
        print("  - Using vector databases for RAG")
    else:
        print("\n" + "=" * 60)
        print("Training Failed!")
        print("=" * 60)

if __name__ == "__main__":
    main()

