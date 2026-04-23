@echo off
chcp 65001 >nul
title Fireworks Safety System - Setup & Start

echo 🎆 Fireworks Safety System - Setup & Start
echo ==========================================

REM Check if Python is installed
echo 🔍 Checking for Python installation...
python --version >nul 2>&1
if %errorlevel% == 0 (
    set PYTHON_CMD=python
    echo ✅ Python found
    for /f "tokens=*" %%i in ('python --version') do echo ✅ %%i
) else (
    python3 --version >nul 2>&1
    if %errorlevel% == 0 (
        set PYTHON_CMD=python3
        echo ✅ Python3 found
        for /f "tokens=*" %%i in ('python3 --version') do echo ✅ %%i
    ) else (
        echo ❌ Python not found!
        echo Please install Python 3.7 or higher from https://python.org
        echo After installation, run this script again.
        pause
        exit /b 1
    )
)

REM Check Python version
echo 🔍 Checking Python version...
%PYTHON_CMD% -c "import sys; exit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python version too old (requires 3.7+)
    echo Please upgrade Python and run this script again.
    pause
    exit /b 1
)
echo ✅ Python version meets requirements

REM Check if pip is available
echo 🔍 Checking for pip...
pip --version >nul 2>&1
if %errorlevel% == 0 (
    set PIP_CMD=pip
    echo ✅ pip found
) else (
    pip3 --version >nul 2>&1
    if %errorlevel% == 0 (
        set PIP_CMD=pip3
        echo ✅ pip3 found
    ) else (
        echo ❌ pip not found! Installing pip...
        %PYTHON_CMD% -m ensurepip --upgrade
        pip --version >nul 2>&1
        if %errorlevel% == 0 (
            set PIP_CMD=pip
            echo ✅ pip installed successfully
        ) else (
            echo ❌ Failed to install pip. Please install manually.
            pause
            exit /b 1
        )
    )
)

REM Create virtual environment
echo 🌟 Creating virtual environment...
if not exist "venv" (
    %PYTHON_CMD% -m venv venv
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment already exists
)

REM Activate virtual environment
echo 🔌 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️  Upgrading pip...
%PIP_CMD% install --upgrade pip

REM Install requirements
echo 📦 Installing project requirements...
if exist "requirements.txt" (
    %PIP_CMD% install -r requirements.txt
    echo ✅ Requirements installed successfully
) else (
    echo ⚠️  requirements.txt not found, installing manually...
    %PIP_CMD% install Flask==2.3.3 Jinja2==3.1.2 Werkzeug==2.3.7
    echo ✅ Core requirements installed
)

REM Verify installations
echo 🔍 Verifying installations...
%PYTHON_CMD% -c "import flask; print('✅ Flask:', flask.__version__)" 2>nul || echo ❌ Flask installation failed
%PYTHON_CMD% -c "import jinja2; print('✅ Jinja2:', jinja2.__version__)" 2>nul || echo ❌ Jinja2 installation failed
%PYTHON_CMD% -c "import werkzeug; print('✅ Werkzeug:', werkzeug.__version__)" 2>nul || echo ❌ Werkzeug installation failed

REM Check if app.py exists
if not exist "app.py" (
    echo ❌ app.py not found in current directory!
    echo Please make sure you're in the correct project directory.
    pause
    exit /b 1
)

REM Start the application
echo 🚀 Starting Fireworks Safety System...
echo ==========================================
echo Application will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo ==========================================

REM Wait a moment before starting
timeout /t 2 /nobreak >nul

REM Start the Flask application
%PYTHON_CMD% app.py

REM Script will continue here when Flask server is stopped
echo 👋 Fireworks Safety System stopped
pause
