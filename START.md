# 1. Install dependencies
uv sync

# 2. Create Ollama model (first time only)
uv run python scripts/create_ollama_model.py

# 3. Start services (two terminals)
# Terminal 1:
uv run python order_api.py

# Terminal 2:
uv run python app.py