# MARKO System Launcher - النسخة المصححة
Clear-Host
Write-Host "========================================" -ForegroundColor Green
Write-Host "     🚀 نظام MARKO الأصلي - التشغيل     " -ForegroundColor White -BackgroundColor DarkGreen
Write-Host "========================================" -ForegroundColor Green

Write-Host "`n📋 الملفات الأصلية المتاحة:" -ForegroundColor Cyan
Write-Host "1. MARKO_COMPLETE.ps1 (الأكثر اكتمالاً)" -ForegroundColor White
Write-Host "2. MARKO_CONTROL.ps1 (نظام التحكم)" -ForegroundColor White
Write-Host "3. MARKO_SIMPLE.ps1 (النسخة البسيطة)" -ForegroundColor White

$choice = Read-Host "`nاختر رقم الملف للتشغيل (1-3)"

switch ($choice) {
    "1" { 
        Write-Host "⚡ تشغيل MARKO_COMPLETE.ps1..." -ForegroundColor Green
        try {
            . "C:\MARKO\MARKO_COMPLETE.ps1"
        } catch {
            Write-Host "❌ حدث خطأ: $_" -ForegroundColor Red
            Write-Host "📄 عرض المحتوى بدلاً من ذلك..." -ForegroundColor Yellow
            Get-Content "C:\MARKO\MARKO_COMPLETE.ps1" | Select-Object -First 100
        }
    }
    "2" { 
        Write-Host "🎮 تشغيل MARKO_CONTROL.ps1..." -ForegroundColor Cyan
        try {
            . "C:\MARKO\MARKO_CONTROL.ps1"
        } catch {
            Write-Host "❌ حدث خطأ: $_" -ForegroundColor Red
            Write-Host "📄 عرض المحتوى..." -ForegroundColor Yellow
            Get-Content "C:\MARKO\MARKO_CONTROL.ps1" | Select-Object -First 100
        }
    }
    "3" { 
        Write-Host "⚡ تشغيل MARKO_SIMPLE.ps1..." -ForegroundColor Yellow
        try {
            . "C:\MARKO\MARKO_SIMPLE.ps1"
        } catch {
            Write-Host "❌ حدث خطأ: $_" -ForegroundColor Red
            Write-Host "📄 عرض المحتوى..." -ForegroundColor Yellow
            Get-Content "C:\MARKO\MARKO_SIMPLE.ps1" | Select-Object -First 100
        }
    }
    default {
        Write-Host "❌ اختيار غير صالح" -ForegroundColor Red
    }
}

Write-Host "`n🎯 تم الانتهاء. اضغط Enter للخروج..." -ForegroundColor Gray
pause
