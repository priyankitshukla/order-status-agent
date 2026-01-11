"""
True Fine-Tuning Script for Ollama Model
This script shows how to prepare data for actual fine-tuning
Note: Ollama doesn't support fine-tuning directly yet, so this prepares data
for use with external tools like Unsloth or Axolotl
"""

import json
import requests
from typing import List, Dict
import os

def fetch_all_order_data() -> Dict:
    """Fetch all order data from the REST API"""
    order_data = {}
    try:
        # Get all accounts
        response = requests.get("http://localhost:8000/api/accounts", timeout=5)
        if response.status_code == 200:
            accounts = response.json().get("accounts", [])
            
            for acc in accounts:
                acc_num = acc["account_number"]
                acc_response = requests.get(f"http://localhost:8000/api/account/{acc_num}", timeout=5)
                if acc_response.status_code == 200:
                    order_data[acc_num] = acc_response.json()
        
        return order_data
    except Exception as e:
        print(f"Error fetching data: {e}")
        return {}

def generate_training_examples(order_data: Dict) -> List[Dict]:
    """Generate comprehensive training examples from order data"""
    examples = []
    
    for acc_num, acc_info in order_data.items():
        customer_name = acc_info.get("customer_name", "")
        orders = acc_info.get("orders", [])
        
        # Example 1: Welcome message
        examples.append({
            "messages": [
                {
                    "role": "system",
                    "content": "You are a helpful order status assistant. Provide friendly, professional responses about order statuses."
                },
                {
                    "role": "user",
                    "content": f"What is my order status for account {acc_num}?"
                },
                {
                    "role": "assistant",
                    "content": f"Welcome! Here are your recent orders for account {acc_num}:\n\n" + 
                               "\n".join([
                                   f"{i+1}. {order['order_id']} - {order['status']} ({order.get('order_date', 'N/A')})"
                                   for i, order in enumerate(orders[:4])
                               ])
                }
            ]
        })
        
        # Example 2: Specific order details
        for order in orders[:2]:  # Use first 2 orders per account
            order_id = order.get("order_id", "")
            status = order.get("status", "")
            items = ", ".join(order.get("items", []))
            
            examples.append({
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a helpful order status assistant."
                    },
                    {
                        "role": "user",
                        "content": f"Show me details for order {order_id}"
                    },
                    {
                        "role": "assistant",
                        "content": f"Order {order_id} Details:\n" +
                                   f"Status: {status}\n" +
                                   f"Items: {items}\n" +
                                   f"Order Date: {order.get('order_date', 'N/A')}\n" +
                                   (f"Delivery Date: {order.get('delivery_date', order.get('estimated_delivery', 'N/A'))}\n" if order.get('delivery_date') or order.get('estimated_delivery') else "") +
                                   f"Total: ${order.get('total_amount', 0):.2f}"
                    }
                ]
            })
        
        # Example 3: Status-specific queries
        for status_type in ["Pending", "In Transit", "Delivered"]:
            status_orders = [o for o in orders if o.get("status") == status_type]
            if status_orders:
                examples.append({
                    "messages": [
                        {
                            "role": "system",
                            "content": "You are a helpful order status assistant."
                        },
                        {
                            "role": "user",
                            "content": f"What {status_type.lower()} orders do I have?"
                        },
                        {
                            "role": "assistant",
                            "content": f"You have {len(status_orders)} {status_type.lower()} order(s):\n" +
                                       "\n".join([
                                           f"- {o['order_id']}: {', '.join(o.get('items', []))}"
                                           for o in status_orders[:3]
                                       ])
                        }
                    ]
                })
    
    return examples

def create_training_dataset(output_file: str = "fine_tuning_dataset.jsonl"):
    """Create a comprehensive training dataset for fine-tuning"""
    print("Fetching order data from API...")
    order_data = fetch_all_order_data()
    
    if not order_data:
        print("⚠ Warning: Could not fetch from API, using sample data")
        # Fallback sample data
        order_data = {
            "ACC001": {
                "account_number": "ACC001",
                "customer_name": "John Doe",
                "orders": [
                    {
                        "order_id": "ORD-2024-001",
                        "status": "Delivered",
                        "items": ["Laptop", "Mouse"],
                        "order_date": "2024-01-15",
                        "delivery_date": "2024-01-20",
                        "total_amount": 1250.00
                    }
                ]
            }
        }
    
    print(f"Generating training examples from {len(order_data)} accounts...")
    examples = generate_training_examples(order_data)
    
    print(f"Created {len(examples)} training examples")
    
    # Save to JSONL file
    with open(output_file, "w", encoding="utf-8") as f:
        for example in examples:
            f.write(json.dumps(example) + "\n")
    
    print(f"✓ Training dataset saved to: {output_file}")
    print(f"  Total examples: {len(examples)}")
    
    return output_file, len(examples)

def create_unsloth_training_script():
    """Create a script for training with Unsloth"""
    script_content = '''"""
Fine-tuning script using Unsloth
Run this after installing: pip install unsloth
"""

from unsloth import FastLanguageModel
from datasets import load_dataset
from trl import SFTTrainer
from transformers import TrainingArguments
import torch

# Load model
print("Loading model...")
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="unsloth/llama-3.2-3b",
    max_seq_length=2048,
    dtype=None,
    load_in_4bit=True,
)

# Prepare for training
model = FastLanguageModel.get_peft_model(model)
FastLanguageModel.for_training(model)

# Load training data
print("Loading training data...")
dataset = load_dataset("json", data_files="fine_tuning_dataset.jsonl", split="train")

# Training arguments
training_args = TrainingArguments(
    per_device_train_batch_size=2,
    gradient_accumulation_steps=4,
    warmup_steps=5,
    max_steps=50,  # Adjust based on your dataset size
    learning_rate=2e-4,
    fp16=not torch.cuda.is_bf16_supported(),
    bf16=torch.cuda.is_bf16_supported(),
    logging_steps=1,
    output_dir="outputs",
    optim="adamw_torch",
)

# Create trainer
trainer = SFTTrainer(
    model=model,
    train_dataset=dataset,
    dataset_text_field="text",
    max_seq_length=2048,
    tokenizer=tokenizer,
    args=training_args,
)

# Train
print("Starting training...")
trainer.train()

# Save model
print("Saving model...")
model.save_pretrained("priyankit_model_finetuned")

print("✓ Training complete!")
print("Model saved to: priyankit_model_finetuned")
'''
    
    with open("train_with_unsloth.py", "w", encoding="utf-8") as f:
        f.write(script_content)
    
    print("✓ Created train_with_unsloth.py")
    print("  Install Unsloth: pip install unsloth")
    print("  Then run: python train_with_unsloth.py")

def main():
    print("=" * 60)
    print("Fine-Tuning Dataset Preparation")
    print("=" * 60)
    print()
    
    # Create training dataset
    dataset_file, num_examples = create_training_dataset()
    
    print()
    print("=" * 60)
    print("Next Steps for True Fine-Tuning")
    print("=" * 60)
    print()
    print("Option 1: Use Unsloth (Recommended)")
    print("  1. pip install unsloth")
    print("  2. python train_with_unsloth.py")
    print()
    print("Option 2: Use Axolotl")
    print("  1. git clone https://github.com/OpenAccess-AI-Collective/axolotl")
    print("  2. Follow Axolotl documentation")
    print()
    print("Option 3: Use Hugging Face Transformers")
    print("  1. pip install transformers datasets")
    print("  2. Use fine_tuning_dataset.jsonl with Transformers")
    print()
    print(f"Your training dataset: {dataset_file} ({num_examples} examples)")
    print()
    
    # Create Unsloth script
    create_unsloth_training_script()
    
    print()
    print("Note: True fine-tuning requires:")
    print("  - GPU (CUDA compatible)")
    print("  - 8GB+ VRAM recommended")
    print("  - Several hours of training time")

if __name__ == "__main__":
    main()

