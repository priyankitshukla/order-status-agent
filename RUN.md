# How to Run the Order Status Agent

## Quick Start Commands

### Prerequisites Check
```bash
# Check if Ollama is running
ollama list

# If not running, start Ollama
ollama serve
```

### Step 1: Install Dependencies
```bash
uv sync
```

### Step 2: Create Ollama Model (First Time Only)
```bash
uv run python scripts/create_ollama_model.py
```

### Step 3: Start Services

#### Option A: Manual (Two Terminals)

**Terminal 1 - Order API:**
```bash
uv run python order_api.py
```
API runs on: `http://localhost:8000`

**Terminal 2 - Web Application:**
```bash
uv run python app.py
```
Web app runs on: `http://localhost:5000`

#### Option B: Using Scripts (Windows)
```bash
scripts\start_services.bat
```

#### Option C: Using Scripts (Linux/Mac)
```bash
chmod +x scripts/start_services.sh
./scripts/start_services.sh
```

### Step 4: Open Browser
Navigate to: **http://localhost:5000**

---

## Complete Setup (First Time)

### 1. Install Dependencies
```bash
uv sync
```

### 2. Create .env File
Create `.env` in project root:
```env
USE_OLLAMA=true
OPENAI_API_KEY=your_key_here  # Optional if using Ollama
SECRET_KEY=your_secret_key
```

### 3. Create Ollama Model
```bash
uv run python scripts/create_ollama_model.py
```

### 4. Verify Setup
```bash
uv run python scripts/test_setup.py
```

### 5. Start Services
```bash
# Terminal 1
uv run python order_api.py

# Terminal 2
uv run python app.py
```

---

## Running in Production

### Using Process Managers

#### Windows (NSSM)
```bash
nssm install OrderAPI "uv" "run python order_api.py"
nssm install OrderWebApp "uv" "run python app.py"
```

#### Linux (systemd)
Create service files for `order-api.service` and `order-webapp.service`

#### Using PM2 (Cross-platform)
```bash
pm2 start order_api.py --name order-api --interpreter uv
pm2 start app.py --name order-webapp --interpreter uv
```

---

## Troubleshooting

### Port Already in Use
```bash
# Windows - Find process using port
netstat -ano | findstr :8000
netstat -ano | findstr :5000

# Kill process (replace PID)
taskkill /PID <PID> /F
```

### Ollama Not Running
```bash
ollama serve
```

### Model Not Found
```bash
uv run python scripts/create_ollama_model.py
```

### Dependencies Missing
```bash
uv sync
```

---

## Testing

### Test API
```bash
curl http://localhost:8000/api/account/ACC001
```

### Test Web App
```bash
curl http://localhost:5000/
```

### Run Full Test Suite
```bash
uv run python scripts/test_setup.py
```

---

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `USE_OLLAMA` | No | `true` | Use Ollama instead of OpenAI |
| `OPENAI_API_KEY` | Yes* | - | OpenAI API key (*required if USE_OLLAMA=false) |
| `SECRET_KEY` | No | - | Flask session secret key |

---

## Account Numbers for Testing

- **ACC001** - John Doe
- **ACC002** - Jane Smith
- **ACC003** - Bob Johnson
- **ACC004** - Alice Williams
- **ACC005** - Charlie Brown

---

## Quick Reference

```bash
# Start everything
uv run python order_api.py & uv run python app.py

# Stop services
# Press Ctrl+C in each terminal

# Check if running
netstat -an | findstr ":8000 :5000"
```

