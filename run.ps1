#!/usr/bin/env pwsh
# ملف تشغيل المساعد الذكي MARKO

Write-Host "🚀 تشغيل MARKO Assistant..." -ForegroundColor Cyan
Write-Host "="*50 -ForegroundColor Magenta

# التحقق من Python
$pythonCheck = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Python غير مثبت!" -ForegroundColor Red
    Write-Host "📦 جاري التثبيت تلقائياً..." -ForegroundColor Yellow
    winget install Python.Python.3.11
    exit
}

# التحقق من البيئة الافتراضية
if (-not (Test-Path "venv")) {
    Write-Host "🔧 إنشاء بيئة افتراضية..." -ForegroundColor Yellow
    python -m venv venv
}

# تفعيل البيئة
Write-Host "⚡ تفعيل البيئة الافتراضية..." -ForegroundColor Green
& .\venv\Scripts\Activate.ps1

# التحقق من المكتبات
Write-Host "📦 التحقق من المتطلبات..." -ForegroundColor Yellow
if (Test-Path "requirements.txt") {
    Write-Host "🔄 تحديث المكتبات..." -ForegroundColor Green
    pip install -r requirements.txt --quiet
} else {
    Write-Host "📝 إنشاء requirements.txt..." -ForegroundColor Yellow
    pip freeze > requirements.txt
}

# إنشاء المجلدات إذا لم تكن موجودة
Write-Host "📁 إنشاء هيكل المجلدات..." -ForegroundColor Cyan
$folders = @("projects", "clients", "data", "exports", "templates", "logs", "models", "backups", "knowledge_base")
foreach ($folder in $folders) {
    if (-not (Test-Path $folder)) {
        New-Item -ItemType Directory -Name $folder -Force | Out-Null
        Write-Host "  ✓ $folder" -ForegroundColor Green
    }
}

# تشغيل المساعد
Write-Host "`n🤖 بدء تشغيل MARKO Assistant..." -ForegroundColor Cyan
Write-Host "="*50 -ForegroundColor Magenta
python main.py
