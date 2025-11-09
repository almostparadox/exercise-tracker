@echo off
REM Exercise Tracker Startup Script
REM This script runs the Exercise Tracker minimized on system startup

REM Change to the directory where this script is located
cd /d "%~dp0"

REM Use full path to Python and run minimized
start /MIN "Exercise Tracker" "C:\Users\Saddam\AppData\Local\Programs\Python\Python310\pythonw.exe" main.py

REM Exit quietly
exit
