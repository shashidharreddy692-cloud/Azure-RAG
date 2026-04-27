@echo off
echo ========================================
echo RAG System with Azure OpenAI
echo ========================================
echo.

echo Activating virtual environment...
call .venv\Scripts\activate
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    echo Please run: uv venv
    pause
    exit /b 1
)
echo.

echo Testing Azure OpenAI connection...
python test_connection.py
echo.

echo Starting FastAPI server...
echo.
echo Server will be available at: http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
python backend.py
