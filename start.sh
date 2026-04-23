#!/bin/bash

# Fireworks Safety System - Auto Setup & Start Script
# This script checks for Python, installs requirements, and starts the application

echo "🎆 Fireworks Safety System - Setup & Start"
echo "=========================================="

# Check if Python is installed
echo "🔍 Checking for Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
    echo "✅ Python3 found: $(python3 --version)"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
    echo "✅ Python found: $(python --version)"
else
    echo "❌ Python not found!"
    echo "Please install Python 3.7 or higher from https://python.org"
    echo "After installation, run this script again."
    read -p "Press Enter to exit..."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$($PYTHON_CMD -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.7"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" = "$REQUIRED_VERSION" ]; then
    echo "✅ Python version $PYTHON_VERSION meets requirements (>= $REQUIRED_VERSION)"
else
    echo "❌ Python version $PYTHON_VERSION is too old (requires >= $REQUIRED_VERSION)"
    echo "Please upgrade Python and run this script again."
    read -p "Press Enter to exit..."
    exit 1
fi

# Check if pip is available
echo "🔍 Checking for pip..."
if command -v pip3 &> /dev/null; then
    PIP_CMD="pip3"
elif command -v pip &> /dev/null; then
    PIP_CMD="pip"
else
    echo "❌ pip not found! Installing pip..."
    $PYTHON_CMD -m ensurepip --upgrade
    if command -v pip3 &> /dev/null; then
        PIP_CMD="pip3"
    elif command -v pip &> /dev/null; then
        PIP_CMD="pip"
    else
        echo "❌ Failed to install pip. Please install manually."
        read -p "Press Enter to exit..."
        exit 1
    fi
fi

echo "✅ Using pip: $($PIP_CMD --version)"

# Create virtual environment (recommended)
echo "🌟 Creating virtual environment..."
if [ ! -d "venv" ]; then
    $PYTHON_CMD -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows
    source venv/Scripts/activate
else
    # Linux/Mac
    source venv/bin/activate
fi

# Upgrade pip in virtual environment
echo "⬆️  Upgrading pip..."
$PIP_CMD install --upgrade pip

# Install requirements
echo "📦 Installing project requirements..."
if [ -f "requirements.txt" ]; then
    $PIP_CMD install -r requirements.txt
    echo "✅ Requirements installed successfully"
else
    echo "⚠️  requirements.txt not found, installing manually..."
    $PIP_CMD install Flask==2.3.3 Jinja2==3.1.2 Werkzeug==2.3.7
    echo "✅ Core requirements installed"
fi

# Verify installations
echo "🔍 Verifying installations..."
$PYTHON_CMD -c "import flask; print('✅ Flask:', flask.__version__)" 2>/dev/null || echo "❌ Flask installation failed"
$PYTHON_CMD -c "import jinja2; print('✅ Jinja2:', jinja2.__version__)" 2>/dev/null || echo "❌ Jinja2 installation failed"
$PYTHON_CMD -c "import werkzeug; print('✅ Werkzeug:', werkzeug.__version__)" 2>/dev/null || echo "❌ Werkzeug installation failed"

# Check if app.py exists
if [ ! -f "app.py" ]; then
    echo "❌ app.py not found in current directory!"
    echo "Please make sure you're in the correct project directory."
    read -p "Press Enter to exit..."
    exit 1
fi

# Start the application
echo "🚀 Starting Fireworks Safety System..."
echo "=========================================="
echo "Application will be available at: http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo "=========================================="

# Wait a moment before starting
sleep 2

# Start the Flask application
$PYTHON_CMD app.py

# Script will continue here when Flask server is stopped
echo "👋 Fireworks Safety System stopped"
read -p "Press Enter to exit..."
