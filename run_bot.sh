#!/bin/bash

# Instagram to YouTube Bot Launcher for Linux/Mac/VPS

echo ""
echo "================================================"
echo "   Instagram to YouTube Bot"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ using:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "  Mac: brew install python3"
    exit 1
fi

echo "Python version: $(python3 --version)"
echo ""

# Check and install dependencies
echo "Checking dependencies..."
python3 -m pip show schedule > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    python3 -m pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to install dependencies"
        exit 1
    fi
fi

echo ""
echo "Starting Instagram to YouTube Bot..."
echo ""
echo "Configuration:"
echo "  - INSTAGRAM_USERNAME can be set via environment variable or .env file"
echo "  - client_secret.json must be in the current directory"
echo ""
echo "To set Instagram username:"
echo "  export INSTAGRAM_USERNAME=your_username"
echo "  OR edit .env file and set INSTAGRAM_USERNAME=your_username"
echo ""
echo "Bot will start now..."
echo "Press Ctrl+C to stop"
echo ""

# Load .env file if it exists
if [ -f ".env" ]; then
    echo "Loading .env configuration..."
    set -a
    source .env
    set +a
fi

# Run the bot
python3 bot.py

if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Bot failed to start"
    echo "Check bot.log for details"
    exit 1
fi
