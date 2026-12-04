@echo off
title Testlarni Ishga Tushirish
echo ==========================================================
echo    Avtomatlashtirilgan Pytest Testlarini Sinash
echo    Mualliflar: Valiyev Jahongir, Xaitqulov Baxtiyor
echo ==========================================================
cd /d "%~dp0"

set "PY_CMD=python"
if exist "venv\Scripts\python.exe" (
    set "PY_CMD=venv\Scripts\python.exe"
)

"%PY_CMD%" -c "import pytest, httpx" >nul 2>nul
if errorlevel 1 (
    echo Pytest va httpx o'rnatilmoqda...
    "%PY_CMD%" -m pip install pytest httpx
)

"%PY_CMD%" -m pytest tests/test_auction.py -v
pause
