#!/usr/bin/env bash
cd "$(dirname "$0")" || exit 1

echo "=========================================================="
echo "   AvtoZor Auksion - Avtomobil Savdosi (macOS)"
echo "   Kurs: DevOps Basics"
echo "   Mualliflar: Valiyev Jahongir, Xaitqulov Baxtiyor"
echo "=========================================================="

if ! command -v python3 >/dev/null 2>&1; then
    echo "[XATO] python3 topilmadi!"
    echo "O'rnatish uchun: https://www.python.org/downloads/macos/ yoki 'brew install python'"
    read -r -p "Chiqish uchun Enter bosing..."
    exit 1
fi

if [ ! -d "venv" ]; then
    echo "Virtual muhit (venv) yaratilmoqda..."
    python3 -m venv venv
fi

# shellcheck disable=SC1091
source venv/bin/activate

if ! python -c "import fastapi, uvicorn, sqlalchemy, pydantic_settings, jinja2, multipart" >/dev/null 2>&1; then
    echo "Kerakli Python kutubxonalari o'rnatilmoqda (birinchi marta ishga tushirish)..."
    pip install --upgrade pip
    pip install fastapi "uvicorn[standard]" sqlalchemy pydantic pydantic-settings jinja2 python-multipart
fi

echo "Server ishga tushirilmoqda va brauzer ochilmoqda..."
(sleep 3 && open "http://127.0.0.1:8000") &
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
