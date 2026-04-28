#!/bin/bash

echo ""
echo "========================================"
echo "  Tamil NLP App - Quick Start"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/update dependencies
echo "Installing dependencies..."
pip install -r requirements.txt -q

# Run the Flask backend
echo ""
echo "========================================"
echo "  Starting Tamil NLP Engine Backend..."
echo "========================================"
echo ""
echo "Flask server will start on http://localhost:5000"
echo ""
echo "NEXT STEP:"
echo "1. Open your browser"
echo "2. Navigate to: grammar.html (open the file)"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python backend.py
