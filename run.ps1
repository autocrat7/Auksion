# ==============================================================================
# PowerShell Launcher Script for Online Auction Application
# Authors: Valiyev Jahongir, Xaitqulov Baxtiyor
# Course: DevOps Basics
# ==============================================================================

param (
    [string]$Mode = "docker"
)

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "   Online Auksion Tizimi - DevOps Basics Amaliy Ishi" -ForegroundColor Yellow
Write-Host "   Mualliflar: Valiyev Jahongir, Xaitqulov Baxtiyor" -ForegroundColor Green
Write-Host "==========================================================" -ForegroundColor Cyan

if ($Mode -eq "docker") {
    Write-Host "`n[1/3] Docker va Docker Compose tekshirilmoqda..." -ForegroundColor Cyan
    if (!(Get-Command docker -ErrorAction SilentlyContinue)) {
        Write-Host "XATO: Docker o'rnatilmagan yoki PATH ga qo'shilmagan!" -ForegroundColor Red
        Write-Host "Lokal rejimda ishga tushirish uchun: .\run.ps1 -Mode local" -ForegroundColor Yellow
        exit 1
    }

    Write-Host "[2/3] Konteynerlar ishga tushirilmoqda (docker compose up -d --build)..." -ForegroundColor Cyan
    docker compose up -d --build

    Write-Host "`n[3/3] Muvaffaqiyatli ishga tushdi!" -ForegroundColor Green
    Write-Host "----------------------------------------------------------"
    Write-Host "Veb-sayt (Nginx):    http://localhost" -ForegroundColor Yellow
    Write-Host "FastAPI to'g'ridan:  http://localhost:8000" -ForegroundColor Yellow
    Write-Host "Swagger API Docs:    http://localhost:8000/docs" -ForegroundColor Yellow
    Write-Host "Health Check:        http://localhost/health" -ForegroundColor Yellow
    Write-Host "----------------------------------------------------------"
    Write-Host "Konteynerlarni to'xtatish uchun: docker compose down" -ForegroundColor Gray
}
elseif ($Mode -eq "local") {
    Write-Host "`n[1/3] Lokal Python muhiti tayyorlanmoqda..." -ForegroundColor Cyan
    
    if (!(Test-Path "venv")) {
        Write-Host "Virtual muhit (venv) yaratilmoqda..."
        python -m venv venv
    }

    Write-Host "[2/3] Kerakli kutubxonalar o'rnatilmoqda..." -ForegroundColor Cyan
    .\venv\Scripts\pip install --upgrade pip
    .\venv\Scripts\pip install -r requirements.txt

    Write-Host "`n[3/3] Server ishga tushirilmoqda..." -ForegroundColor Green
    Write-Host "Manzil: http://localhost:8000" -ForegroundColor Yellow
    Write-Host "API Hujjatlari: http://localhost:8000/docs" -ForegroundColor Yellow
    .\venv\Scripts\uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
}
elseif ($Mode -eq "test") {
    Write-Host "`nAvtomatlashtirilgan testlar ishga tushirilmoqda..." -ForegroundColor Cyan
    .\venv\Scripts\pytest tests/ -v
}
else {
    Write-Host "Noto'g'ri rejim. Mavjud variantlar: docker, local, test" -ForegroundColor Red
}
