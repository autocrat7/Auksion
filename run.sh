#!/usr/bin/env bash
# ==============================================================================
# Bash Launcher Script for Online Auction Application
# Authors: Valiyev Jahongir, Xaitqulov Baxtiyor
# Course: DevOps Basics
# ==============================================================================

MODE=${1:-docker}

echo "=========================================================="
echo "   Online Auksion Tizimi - DevOps Basics Amaliy Ishi"
echo "   Mualliflar: Valiyev Jahongir, Xaitqulov Baxtiyor"
echo "=========================================================="

if [ "$MODE" = "docker" ]; then
    echo -e "\n[1/3] Docker compose orqali ishga tushirilmoqda..."
    docker compose up -d --build
    echo -e "\n[2/3] Konteynerlar holati:"
    docker compose ps
    echo -e "\n[3/3] Tizim tayyor!"
    echo "Asosiy veb-sayt (Nginx):    http://localhost"
    echo "FastAPI to'g'ridan-to'g'ri:   http://localhost:8000"
    echo "Swagger interaktiv API:      http://localhost:8000/docs"
    echo "Salomatlik tekshiruvi:       http://localhost/health"
    echo "To'xtatish uchun:            docker compose down"

elif [ "$MODE" = "local" ]; then
    echo -e "\n[1/3] Python virtual muhiti tayyorlanmoqda..."
    if [ ! -d "venv" ]; then
        python3 -m venv venv
    fi
    source venv/bin/activate
    echo -e "[2/3] Paketlar o'rnatilmoqda..."
    pip install --upgrade pip
    pip install -r requirements.txt || pip install fastapi "uvicorn[standard]" sqlalchemy pydantic pydantic-settings jinja2 python-multipart
    echo -e "\n[3/3] FastAPI serveri ishga tushirilmoqda..."
    uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

elif [ "$MODE" = "test" ]; then
    source venv/bin/activate
    pytest tests/ -v
fi
