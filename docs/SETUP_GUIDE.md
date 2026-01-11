# Order Status Agent - Complete Setup Guide

## Overview

This is a comprehensive order status management system with:
- **REST API** for order data management
- **Ollama Integration** with custom `priyankit_model`
- **Web Chat Interface** with modern UI
- **OpenAI Support** as fallback
- **Welcome messages** based on account numbers
- **Order listing and selection** functionality

## Prerequisites

1. **Python 3.10+** installed
2. **Ollama** installed and running locally
3. **uv** package manager (or use pip)

## Installation Steps

### 1. Install Dependencies

```bash
# Using uv (recommended)
uv sync

# Or using pip
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root:

```env
# OpenAI API Key (required if not using Ollama)
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Use Ollama instead of OpenAI (default: true)
USE_OLLAMA=true

# Optional: Flask secret key
SECRET_KEY=your_secret_key_here
```

### 3. Create Ollama Model

Run the script to create the `priyankit_model`:

```bash
python create_ollama_model.py
```

This will:
- Check if Ollama is running
- Create a Modelfile with system prompts
- Create the `priyankit_model` in Ollama

**Note:** Make sure Ollama is running (`ollama serve`) before running this script.

### 4. Start the Order REST API

In a terminal, start the FastAPI service:

```bash
python order_api.py
```

The API will run on `http://localhost:8000`

You can test it by visiting:
- `http://localhost:8000/` - API info
- `http://localhost:8000/api/account/ACC001` - Get account data
- `http://localhost:8000/api/account/ACC001/orders?limit=4` - Get last 4 orders

### 5. Start the Web Application

In another terminal, start the Flask web app:

```bash
python app.py
```

The web interface will be available at `http://localhost:5000`

## Usage

### Web Interface

1. Open `http://localhost:5000` in your browser
2. Enter an account number (e.g., ACC001, ACC002, etc.)
3. Click "Set Account"
4. You'll see a welcome message with your name
5. The last 4 orders will be displayed
6. Click on any order ID or ask questions about orders

### Available Account Numbers

- **ACC001** - John Doe
- **ACC002** - Jane Smith
- **ACC003** - Bob Johnson
- **ACC004** - Alice Williams
- **ACC005** - Charlie Brown

### Example Queries

- "Show me my orders"
- "What's the status of ORD-2024-001?"
- "Tell me about my pending orders"
- "Show details for ORD-2024-005"

## Project Structure

```
order-status-agent/
├── app.py                      # Flask web application
├── order_api.py                # FastAPI REST service
├── enhanced_agent.py           # Enhanced agent (OpenAI/Ollama)
├── create_ollama_model.py      # Script to create Ollama model
├── order_status_agent.py       # Original agent (legacy)
├── templates/
│   └── chat.html              # Web UI template
├── static/
│   ├── css/
│   │   └── style.css         # Styling
│   └── js/
│       └── chat.js           # Frontend JavaScript
├── requirements.txt           # Python dependencies
├── pyproject.toml            # Project configuration
├── .env                      # Environment variables (create this)
└── SETUP_GUIDE.md           # This file
```

## API Endpoints

### Order REST API (Port 8000)

- `GET /` - API information
- `GET /api/account/{account_number}` - Get account data
- `GET /api/account/{account_number}/orders?limit=4` - Get orders (with optional limit)
- `GET /api/order/{order_id}` - Get specific order details
- `GET /api/accounts` - List all accounts

### Web Application API (Port 5000)

- `GET /` - Main chat interface
- `POST /api/chat` - Send chat message
- `POST /api/set-account` - Set account number
- `GET /api/get-orders` - Get orders for current account
- `GET /api/get-order/<order_id>` - Get specific order
- `POST /api/reset` - Reset session

## Features

### 1. Welcome Message
- Automatically greets users by name based on account number
- Example: "Welcome Mr. John Doe!"

### 2. Order Listing
- Shows last 4 orders for the account
- Displays order ID, status, items, dates, and amounts
- Clickable order IDs for quick access

### 3. Order Details
- Detailed view when an order is selected
- Includes tracking numbers, delivery dates, locations
- Status-specific information (delivered, in transit, etc.)

### 4. Dual Model Support
- **Ollama** (default): Uses `priyankit_model` for local processing
- **OpenAI**: Fallback option using GPT models
- Switchable via `USE_OLLAMA` environment variable

### 5. REST API Integration
- Fetches data from local REST service
- Can be extended to connect to external APIs
- Supports both dummy data and real data sources

## Troubleshooting

### Ollama Not Running
```
Error: Ollama is not running!
```
**Solution:** Start Ollama with `ollama serve` in a terminal

### Model Not Found
```
Error: Model 'priyankit_model' not found
```
**Solution:** Run `python create_ollama_model.py` to create the model

### Order API Not Running
```
Warning: Order API might not be running
```
**Solution:** Start the API with `python order_api.py` in a separate terminal

### Port Already in Use
```
Error: Address already in use
```
**Solution:** 
- Change ports in `app.py` (Flask) or `order_api.py` (FastAPI)
- Or stop the process using the port

## Development

### Adding New Orders

Edit `order_api.py` and add orders to the `ORDER_DATA` dictionary.

### Customizing the Model

Edit `create_ollama_model.py` to modify the system prompts in the Modelfile.

### Styling Changes

Modify `static/css/style.css` for UI customization.

### Adding Features

- Backend: Edit `app.py` or `enhanced_agent.py`
- Frontend: Edit `static/js/chat.js` or `templates/chat.html`

## Production Deployment

For production:

1. Set `USE_OLLAMA=false` if using OpenAI
2. Set a strong `SECRET_KEY` in `.env`
3. Use a production WSGI server (e.g., Gunicorn)
4. Set up proper CORS policies
5. Use environment variables for all sensitive data
6. Enable HTTPS

## Support

For issues or questions:
1. Check that all services are running
2. Verify environment variables are set
3. Check terminal output for error messages
4. Ensure Ollama model is created: `ollama list`

## License

This project is for educational/demonstration purposes.

