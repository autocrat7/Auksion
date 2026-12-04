@echo off
setlocal enabledelayedexpansion
title AvtoZor Auksion - Avtomobil Savdosi (DevOps Basics)
echo ==========================================================
echo    AvtoZor Auksion - Avtomobil Savdosi Platformasi
echo    Kurs: DevOps Basics
echo    Mualliflar: Valiyev Jahongir, Xaitqulov Baxtiyor
echo ==========================================================
cd /d "%~dp0"

set "PY_CMD=python"
where python >nul 2>nul
if errorlevel 1 (
    where py >nul 2>nul
    if errorlevel 1 (
        echo [XATO] Python topilmadi! Iltimos python.org saytidan Python o'rnating.
        pause
        exit /b 1
    )
    set "PY_CMD=py"
)

if exist "venv\Scripts\python.exe" (
    set "PY_CMD=venv\Scripts\python.exe"
)

"!PY_CMD!" -c "import fastapi, uvicorn, sqlalchemy, pydantic_settings, jinja2, multipart" >nul 2>nul
if not errorlevel 1 goto start_server

echo Kerakli Python kutubxonalari o'rnatilmoqda (birinchi marta ishga tushirish)...
if not exist "venv\Scripts\python.exe" (
    "!PY_CMD!" -m venv venv
)
set "PY_CMD=venv\Scripts\python.exe"
"!PY_CMD!" -m pip install --upgrade pip
"!PY_CMD!" -m pip install fastapi "uvicorn[standard]" sqlalchemy pydantic pydantic-settings jinja2 python-multipart

:start_server
echo Server ishga tushirilmoqda va brauzer ochilmoqda...
start "" cmd /c "timeout /t 3 /nobreak >nul && start http://127.0.0.1:8000"
"!PY_CMD!" -m uvicorn app.main:app --host 127.0.0.1 --port 8000
pause
