#!/bin/bash

echo "========================================"
echo "NLP Model Deployment - FastAPI"
echo "========================================"
echo

echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8+ from python.org"
    exit 1
fi

echo "Python found: $(python3 --version)"
echo

echo "Starting FastAPI server..."
echo "The API will be available at: http://localhost:8000"
echo "Interactive docs will be at: http://localhost:8000/docs"
echo
echo "Press Ctrl+C to stop the server"
echo

python3 app.py
