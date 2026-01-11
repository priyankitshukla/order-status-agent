"""
Test script to verify all components are set up correctly
"""

import requests
import sys
import os
from dotenv import load_dotenv

load_dotenv()

def test_order_api():
    """Test if Order API is running"""
    print("Testing Order API...")
    try:
        response = requests.get("http://localhost:8000/", timeout=2)
        if response.status_code == 200:
            print("✓ Order API is running")
            return True
        else:
            print(f"✗ Order API returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Order API is not running: {e}")
        return False

def test_ollama():
    """Test if Ollama is running"""
    print("\nTesting Ollama...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        if response.status_code == 200:
            models = response.json().get("models", [])
            model_names = [m.get("name", "").split(":")[0] for m in models]
            if "priyankit_model" in model_names:
                print("✓ Ollama is running and priyankit_model is available")
                return True
            else:
                print("⚠ Ollama is running but priyankit_model not found")
                print(f"  Available models: {', '.join(model_names)}")
                print("  Run: python create_ollama_model.py")
                return False
        else:
            print(f"✗ Ollama returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Ollama is not running: {e}")
        print("  Start Ollama with: ollama serve")
        return False

def test_web_app():
    """Test if Web App is running"""
    print("\nTesting Web Application...")
    try:
        response = requests.get("http://localhost:5000/", timeout=2)
        if response.status_code == 200:
            print("✓ Web Application is running")
            return True
        else:
            print(f"✗ Web App returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Web Application is not running: {e}")
        return False

def test_account_data():
    """Test fetching account data"""
    print("\nTesting Account Data...")
    try:
        response = requests.get("http://localhost:8000/api/account/ACC001", timeout=2)
        if response.status_code == 200:
            data = response.json()
            if "customer_name" in data and "orders" in data:
                print(f"✓ Account data accessible (Found: {data['customer_name']})")
                return True
            else:
                print("✗ Account data format incorrect")
                return False
        else:
            print(f"✗ Could not fetch account data: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error fetching account data: {e}")
        return False

def check_environment():
    """Check environment variables"""
    print("\nChecking Environment...")
    use_ollama = os.getenv("USE_OLLAMA", "true").lower() == "true"
    openai_key = os.getenv("OPENAI_API_KEY")
    
    if use_ollama:
        print("✓ Using Ollama (USE_OLLAMA=true)")
    else:
        if openai_key:
            print("✓ Using OpenAI (API key found)")
        else:
            print("⚠ Using OpenAI but OPENAI_API_KEY not set")
            return False
    
    return True

def main():
    print("=" * 60)
    print("Order Status Agent - Setup Verification")
    print("=" * 60)
    print()
    
    results = []
    
    results.append(("Environment", check_environment()))
    results.append(("Order API", test_order_api()))
    results.append(("Ollama", test_ollama()))
    results.append(("Web App", test_web_app()))
    results.append(("Account Data", test_account_data()))
    
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{name:20} {status}")
    
    print()
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready to use.")
        print("\nOpen http://localhost:5000 in your browser")
        return 0
    else:
        print("\n⚠ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

