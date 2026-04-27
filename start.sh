#!/bin/bash

echo "========================================"
echo "RAG System with Azure OpenAI"
echo "========================================"
echo ""

echo "Checking Python installation..."
python --version
if [ $? -ne 0 ]; then
    echo "ERROR: Python is not installed or not in PATH"
    exit 1
fi
echo ""

echo "Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo ""

echo "Testing Azure OpenAI connection..."
python test_connection.py
echo ""

echo "Starting FastAPI server..."
echo ""
echo "Server will be available at: http://localhost:8000"
echo "Press Ctrl+C to stop the server"
echo ""
python backend.py
