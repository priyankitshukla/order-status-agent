# Project Structure

## Cleaned Up Structure

```
order-status-agent/
├── app.py                      # Flask web application (main entry)
├── order_api.py                # FastAPI REST service
├── enhanced_agent.py           # AI agent (Ollama/OpenAI)
│
├── templates/                  # Web UI templates
│   └── chat.html              
│
├── static/                     # Static assets
│   ├── css/
│   │   └── style.css          
│   └── js/
│       └── chat.js            
│
├── scripts/                    # Utility scripts
│   ├── create_ollama_model.py  # Create Ollama model
│   ├── train_ollama_model.py   # Training script (prompt-based)
│   ├── fine_tune_ollama.py     # Fine-tuning preparation
│   ├── test_setup.py           # Setup verification
│   ├── start_services.bat       # Windows service starter
│   └── start_services.sh       # Linux/Mac service starter
│
├── docs/                       # Documentation
│   ├── SETUP_GUIDE.md          # Detailed setup
│   ├── AGENT_ARCHITECTURE.md   # Architecture explanation
│   ├── HOW_TRAINING_WORKS.md   # Training guide
│   └── TRAINING_EXPLAINED.md   # Technical training details
│
├── pyproject.toml              # Project configuration
├── requirements.txt            # Python dependencies
├── uv.lock                     # Lock file (uv)
├── .gitignore                  # Git ignore rules
│
├── README.md                   # Main documentation
├── RUN.md                      # Run commands guide
└── PROJECT_STRUCTURE.md        # This file
```

## Removed Files (Not Related to Order Agent)

- ❌ `test.py` - Test file with wrong model
- ❌ `api_request.py` - Test file
- ❌ `tokenizer.py` - Test file  
- ❌ `ollama.py` - Test file
- ❌ `order_status_agent.py` - Old version (replaced by enhanced_agent.py)
- ❌ `example_notebook.ipynb` - Example file
- ❌ `day2/` - Empty test directory
- ❌ `QUICKSTART.md` - Merged into README

## Core Application Files

### Main Application
- **app.py** - Flask web server (port 5000)
- **order_api.py** - FastAPI REST API (port 8000)
- **enhanced_agent.py** - AI agent logic

### Web Interface
- **templates/chat.html** - Chat UI
- **static/css/style.css** - Styling
- **static/js/chat.js** - Frontend logic

### Scripts
- **scripts/create_ollama_model.py** - Create priyankit_model
- **scripts/train_ollama_model.py** - Training (prompt-based)
- **scripts/fine_tune_ollama.py** - Fine-tuning prep
- **scripts/test_setup.py** - Verify setup
- **scripts/start_services.bat/sh** - Service starters

## Quick Commands

### Run Application
```bash
# Terminal 1
uv run python order_api.py

# Terminal 2  
uv run python app.py
```

### Or Use Scripts
```bash
# Windows
scripts\start_services.bat

# Linux/Mac
./scripts/start_services.sh
```

### Create Model (First Time)
```bash
uv run python scripts/create_ollama_model.py
```

### Verify Setup
```bash
uv run python scripts/test_setup.py
```

## Access Points

- **Web UI**: http://localhost:5000
- **REST API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (FastAPI auto-docs)

