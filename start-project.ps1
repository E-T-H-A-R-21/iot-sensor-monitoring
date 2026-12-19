# ==========================================
# IoT SENSOR MONITORING DASHBOARD
# MAIN STARTUP SCRIPT
# ==========================================

$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host " IoT SENSOR MONITORING SYSTEM" -ForegroundColor Cyan
Write-Host " Starting Project..." -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

# 1. Navigate to project directory
Set-Location $PSScriptRoot

# 2. Start Docker containers
Write-Host "`n[1/4] Starting Docker Containers..." -ForegroundColor Yellow

docker compose up -d --build

if ($LASTEXITCODE -ne 0) {
    Write-Host "Docker startup failed!" -ForegroundColor Red
    exit 1
}

# 3. Wait for services
Write-Host "`n[2/4] Waiting for services..." -ForegroundColor Yellow

Start-Sleep -Seconds 10

# 4. Display containers
Write-Host "`n[3/4] Docker Containers Status:" -ForegroundColor Yellow

docker compose ps

# 5. Open Dashboard
Write-Host "`n[4/4] Opening Dashboard..." -ForegroundColor Yellow

Start-Process "http://localhost:8080"

# Open Swagger API documentation
Start-Process "http://localhost:8000/docs"

# Open AWS Console
Start-Process "https://console.aws.amazon.com/ec2/"

Write-Host ""
Write-Host "==========================================" -ForegroundColor Green
Write-Host " PROJECT STARTED SUCCESSFULLY!" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green

Write-Host "`nDashboard: http://localhost:8080" -ForegroundColor Cyan
Write-Host "API Docs:  http://localhost:8000/docs" -ForegroundColor Cyan

Write-Host "`nAll services are running." -ForegroundColor Green