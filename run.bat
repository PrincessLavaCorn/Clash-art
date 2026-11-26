@echo off
title Clash of Clans Wall & Base Crafter
echo =======================================================
echo  Launching Clash of Clans Wall & Base Crafter...
echo =======================================================

set PYTHON_CMD=python
where python >nul 2>nul
if %ERRORLEVEL% neq 0 (
    if exist "%LOCALAPPDATA%\Python\bin\python.exe" (
        set PYTHON_CMD="%LOCALAPPDATA%\Python\bin\python.exe"
    ) else if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" (
        set PYTHON_CMD="%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
    )
)

%PYTHON_CMD% main.py
if %ERRORLEVEL% neq 0 (
    echo.
    echo An error occurred running the application.
    pause
)
