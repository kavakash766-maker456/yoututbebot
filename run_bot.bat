@echo off
REM Instagram to YouTube Bot Launcher for Windows

echo.
echo ================================================
echo   Instagram to YouTube Bot
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo Checking if dependencies are installed...
pip show schedule >nul 2>&1
if errorlevel 1 (
    echo.
    echo Dependencies not found. Installing...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo.
echo.
echo Starting Instagram to YouTube Bot...
echo.
echo Requirements:
echo - Make sure your INSTAGRAM_USERNAME environment variable is set
echo - Make sure client_secret.json is in the current directory
echo.
echo To set Instagram username:
echo   set INSTAGRAM_USERNAME=your_username
echo.
echo Bot will start now...
echo Press Ctrl+C to stop
echo.
pause

REM Run the bot
python bot.py

if errorlevel 1 (
    echo.
    echo ERROR: Bot failed to start
    echo Check bot.log for details
    pause
)
