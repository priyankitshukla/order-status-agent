"""
Script to create and configure the priyankit_model in Ollama
This creates a custom model with system prompts for order status assistance
"""

import requests
import json
import subprocess
import os

OLLAMA_BASE_URL = "http://localhost:11434"

def check_ollama_running():
    """Check if Ollama is running"""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        return response.status_code == 200
    except:
        return False

def create_modelfile():
    """Create Modelfile for priyankit_model"""
    modelfile_content = """FROM llama3.2

SYSTEM \"\"\"You are Priyankit Model, a specialized order status assistant. Your role is to:

1. Provide friendly and professional customer service
2. Help customers check their order status by account number
3. Display order information in a clear and organized manner
4. Answer questions about order details, delivery dates, and tracking
5. Show the last 4 orders when requested
6. Provide detailed order status when a specific order is selected

You have access to order data through a REST API at http://localhost:8000/api/account/{account_number}/orders

When a customer provides their account number:
- Welcome them by name (e.g., "Welcome Mr. John Doe")
- List their last 4 orders with order ID, status, and key details
- Allow them to select an order for more details

Be concise, helpful, and always maintain a professional tone.\"\"\"

PARAMETER temperature 0.7
PARAMETER top_p 0.9
PARAMETER top_k 40
"""
    
    with open("Modelfile", "w", encoding="utf-8") as f:
        f.write(modelfile_content)
    
    print("✓ Modelfile created successfully")
    return "Modelfile"

def create_model():
    """Create the priyankit_model using Ollama"""
    if not check_ollama_running():
        print("❌ Error: Ollama is not running!")
        print("Please start Ollama first: ollama serve")
        return False
    
    # Create Modelfile
    modelfile_path = create_modelfile()
    
    # Create model using ollama create command
    try:
        print(f"\nCreating model 'priyankit_model' from {modelfile_path}...")
        result = subprocess.run(
            ["ollama", "create", "priyankit_model", "-f", modelfile_path],
            capture_output=True,
            text=True,
            check=True
        )
        print("✓ Model 'priyankit_model' created successfully!")
        print(f"Output: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error creating model: {e.stderr}")
        return False
    except FileNotFoundError:
        print("❌ Error: 'ollama' command not found!")
        print("Please make sure Ollama is installed and in your PATH")
        return False

def verify_model():
    """Verify that the model was created successfully"""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get("models", [])
            model_names = [model.get("name", "") for model in models]
            if "priyankit_model" in model_names:
                print("✓ Model verification: priyankit_model is available")
                return True
            else:
                print("⚠ Warning: Model created but not found in list")
                print(f"Available models: {', '.join(model_names)}")
                return False
    except Exception as e:
        print(f"⚠ Warning: Could not verify model: {e}")
        return False

def main():
    print("=" * 60)
    print("Ollama Model Creation Script")
    print("Creating: priyankit_model")
    print("=" * 60)
    print()
    
    if create_model():
        verify_model()
        print("\n" + "=" * 60)
        print("Setup Complete!")
        print("=" * 60)
        print("\nYou can now use 'priyankit_model' in your application.")
        print("\nTo test the model, run:")
        print("  ollama run priyankit_model")
    else:
        print("\n" + "=" * 60)
        print("Setup Failed!")
        print("=" * 60)
        print("\nPlease check the errors above and try again.")

if __name__ == "__main__":
    main()

