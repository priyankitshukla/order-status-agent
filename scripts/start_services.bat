@echo off
echo ========================================
echo Order Status Agent - Service Starter
echo ========================================
echo.

echo Starting Order API (Port 8000)...
start "Order API" cmd /k "cd /d %~dp0.. && uv run python order_api.py"

timeout /t 3 /nobreak >nul

echo Starting Web Application (Port 5000)...
start "Web App" cmd /k "cd /d %~dp0.. && uv run python app.py"

echo.
echo ========================================
echo Services Started!
echo ========================================
echo.
echo Order API: http://localhost:8000
echo Web App: http://localhost:5000
echo.
echo Press any key to exit...
pause >nul

