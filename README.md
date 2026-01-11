# Order Status Agent - Priyankit Model

A comprehensive order status management system with AI-powered chat interface, supporting both Ollama (local) and OpenAI models.

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Ollama installed and running
- uv package manager (or pip)

### Installation

1. **Install dependencies:**
   ```bash
   uv sync
   # or
   pip install -r requirements.txt
   ```

2. **Set up environment:**
   Create a `.env` file:
   ```env
   OPENAI_API_KEY=your_key_here  # Optional if using Ollama
   USE_OLLAMA=true
   SECRET_KEY=your_secret_key
   ```

3. **Create Ollama model:**
   ```bash
   uv run python scripts/create_ollama_model.py
   ```

4. **Start services:**
   
   Terminal 1 - Order API:
   ```bash
   uv run python order_api.py
   ```
   
   Terminal 2 - Web App:
   ```bash
   uv run python app.py
   ```
   
   Or use the startup script:
   ```bash
   # Windows
   scripts\start_services.bat
   
   # Linux/Mac
   ./scripts/start_services.sh
   ```

5. **Open browser:**
   Navigate to `http://localhost:5000`

## 📋 Features

- ✅ **Welcome Messages** - Personalized greetings based on account number
- ✅ **Order Listing** - Shows last 4 orders with status and details
- ✅ **Order Selection** - Click orders to view detailed information
- ✅ **Dual Model Support** - Works with Ollama (priyankit_model) and OpenAI
- ✅ **REST API** - Local API service for order data
- ✅ **Modern UI** - Beautiful, responsive chat interface
- ✅ **Real-time Chat** - Interactive conversation with the AI agent

## 🏗️ Architecture

```
┌─────────────┐
│  Web UI     │  (Flask - Port 5000)
│  (Chat)     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Enhanced   │  (OpenAI/Ollama)
│  Agent      │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Order API  │  (FastAPI - Port 8000)
│  (REST)     │
└─────────────┘
```

## 📁 Project Structure

```
order-status-agent/
├── app.py                    # Flask web application
├── order_api.py              # FastAPI REST service
├── enhanced_agent.py         # AI agent (Ollama/OpenAI)
├── templates/                # Web UI templates
│   └── chat.html            
├── static/                   # Static assets
│   ├── css/style.css        
│   └── js/chat.js           
├── scripts/                  # Utility scripts
│   ├── create_ollama_model.py
│   ├── train_ollama_model.py
│   ├── fine_tune_ollama.py
│   ├── test_setup.py
│   ├── start_services.bat
│   └── start_services.sh
├── docs/                     # Documentation
│   ├── SETUP_GUIDE.md
│   ├── AGENT_ARCHITECTURE.md
│   ├── HOW_TRAINING_WORKS.md
│   └── TRAINING_EXPLAINED.md
├── pyproject.toml            # Project configuration
├── requirements.txt          # Dependencies
├── README.md                 # This file
└── RUN.md                    # Run commands guide
```

## 🎯 Usage Examples

### Account Numbers
- ACC001 - John Doe
- ACC002 - Jane Smith
- ACC003 - Bob Johnson
- ACC004 - Alice Williams
- ACC005 - Charlie Brown

### Sample Queries
- "Show me my orders"
- "What's the status of ORD-2024-001?"
- "Tell me about my pending orders"
- "Show details for ORD-2024-005"

## 🔧 Configuration

### Using Ollama (Default)
Set in `.env`:
```env
USE_OLLAMA=true
```

### Using OpenAI
Set in `.env`:
```env
USE_OLLAMA=false
OPENAI_API_KEY=your_key_here
```

## 📚 Documentation

- **[RUN.md](RUN.md)** - Quick start and run commands
- **[docs/SETUP_GUIDE.md](docs/SETUP_GUIDE.md)** - Detailed setup guide
- **[docs/AGENT_ARCHITECTURE.md](docs/AGENT_ARCHITECTURE.md)** - Architecture explanation
- **[docs/HOW_TRAINING_WORKS.md](docs/HOW_TRAINING_WORKS.md)** - Training guide

## 🛠️ Development

### Adding Orders
Edit `order_api.py` → `ORDER_DATA` dictionary

### Customizing Model
Edit `scripts/create_ollama_model.py` → Modelfile content

### UI Changes
- CSS: `static/css/style.css`
- JavaScript: `static/js/chat.js`
- HTML: `templates/chat.html`

## 🐛 Troubleshooting

**Ollama not running:**
```bash
ollama serve
```

**Model not found:**
```bash
python create_ollama_model.py
```

**Port conflicts:**
Change ports in `app.py` (Flask) or `order_api.py` (FastAPI)

## 📝 API Endpoints

### Order API (Port 8000)
- `GET /api/account/{account_number}` - Get account data
- `GET /api/account/{account_number}/orders?limit=4` - Get orders
- `GET /api/order/{order_id}` - Get order details

### Web App (Port 5000)
- `GET /` - Chat interface
- `POST /api/chat` - Send message
- `POST /api/set-account` - Set account number

## 📦 Dependencies

- Flask - Web framework
- FastAPI - REST API
- OpenAI - AI models
- Ollama - Local AI models
- Requests - HTTP client

See `requirements.txt` for complete list.

## 🎨 Features in Detail

### Welcome Message
Automatically generates personalized welcome based on account:
```
Welcome Mr. John Doe! How can I assist you with your orders today?
```

### Order Display
Shows formatted order list with:
- Order ID (clickable)
- Status with emoji indicators
- Items list
- Dates and amounts
- Quick actions

### Order Details
Detailed view includes:
- Full order information
- Tracking numbers
- Delivery dates
- Current location (if in transit)
- Refund status (if cancelled)

## 🔐 Security Notes

- Never commit `.env` file
- Use strong `SECRET_KEY` in production
- Enable HTTPS for production
- Set proper CORS policies

## 📄 License

Educational/Demonstration purposes

## 👤 Author

Priyankit Shukla

---

For detailed setup instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)
