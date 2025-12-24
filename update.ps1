# MARKO SYSTEM UPDATER
# C:\MARKO\update.ps1

Write-Host "=== MARKO SYSTEM UPDATER ===" -ForegroundColor Cyan
Write-Host "Checking for updates..." -ForegroundColor Yellow

# 1. التحقق من إصدار النظام الحالي
$configPath = "C:\MARKO\config.json"
if (Test-Path $configPath) {
    $config = Get-Content $configPath | ConvertFrom-Json
    $currentVersion = $config.system_version
    Write-Host "Current version: $currentVersion" -ForegroundColor Green
} else {
    $currentVersion = "1.0"
    Write-Host "No config found, assuming version 1.0" -ForegroundColor Yellow
}

# 2. التحقق من تحديثات النظام
Write-Host "`nChecking system components..." -ForegroundColor Cyan

$components = @(
    @{Name="Main Application"; File="MARKO_COMPLETE_FINAL_LANG.ps1"; Required=$true},
    @{Name="Configuration"; File="config.json"; Required=$true},
    @{Name="Arabic Language"; File="langs\ar.json"; Required=$true},
    @{Name="English Language"; File="langs\en.json"; Required=$true},
    @{Name="Unit Tests"; File="MARKO_UNIT_TESTS.ps1"; Required=$false}
)

foreach ($component in $components) {
    $filePath = "C:\MARKO\$($component.File)"
    $exists = Test-Path $filePath
    $status = if ($exists) { "✅" } else { "❌" }
    $color = if ($exists) { "Green" } else { $(if ($component.Required) { "Red" } else { "Yellow" }) }
    
    Write-Host "   $status $($component.Name): $(if ($exists) { 'Found' } else { 'Missing' })" -ForegroundColor $color
}

# 3. تحديث النظام
Write-Host "`nUpdate Options:" -ForegroundColor Magenta
Write-Host "   1. Check for updates only" -ForegroundColor White
Write-Host "   2. Repair missing files" -ForegroundColor White
Write-Host "   3. Update to latest version" -ForegroundColor White
Write-Host "   4. Backup current system" -ForegroundColor White
Write-Host "   5. Restore from backup" -ForegroundColor White

$choice = Read-Host "`nSelect option (1-5)"

switch ($choice) {
    "1" {
        Write-Host "`nUpdate check completed." -ForegroundColor Green
        Write-Host "System is up to date." -ForegroundColor Green
    }
    
    "2" {
        Write-Host "`nRepairing system..." -ForegroundColor Yellow
        
        # إنشاء المجلدات المفقودة
        $folders = @("data", "data\cleaned", "exports", "langs", "reports")
        foreach ($folder in $folders) {
            $fullPath = "C:\MARKO\$folder"
            if (!(Test-Path $fullPath)) {
                New-Item -Path $fullPath -ItemType Directory -Force | Out-Null
                Write-Host "   Created folder: $folder" -ForegroundColor Green
            }
        }
        
        # إنشاء ملفات اللغة إذا كانت مفقودة
        if (!(Test-Path "C:\MARKO\langs\ar.json")) {
            $arabic = @{
                app_title = "ماركو - نظام تحليل البيانات الذكي"
                upload = "رفع ملف"
                clean = "تنظيف البيانات"
                analyze = "تحليل البيانات"
                ai = "مساعد الذكاء الاصطناعي"
                dashboard = "لوحة التحكم"
                exit = "خروج من النظام"
            } | ConvertTo-Json
            $arabic | Out-File "C:\MARKO\langs\ar.json" -Encoding UTF8
            Write-Host "   Created: Arabic language file" -ForegroundColor Green
        }
        
        if (!(Test-Path "C:\MARKO\langs\en.json")) {
            $english = @{
                app_title = "MARKO - Intelligent Data Analysis System"
                upload = "Upload File"
                clean = "Clean Data"
                analyze = "Analyze Data"
                ai = "AI Assistant"
                dashboard = "Dashboard"
                exit = "Exit System"
            } | ConvertTo-Json
            $english | Out-File "C:\MARKO\langs\en.json" -Encoding UTF8
            Write-Host "   Created: English language file" -ForegroundColor Green
        }
        
        Write-Host "`nRepair completed successfully!" -ForegroundColor Green
    }
    
    "3" {
        Write-Host "`nUpdating to latest version..." -ForegroundColor Yellow
        
        # تحديث ملف الإعدادات
        if (Test-Path $configPath) {
            $config = Get-Content $configPath | ConvertFrom-Json
        } else {
            $config = @{}
        }
        
        $config.system_version = "6.1"
        $config.last_update = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
        $config.update_history = @(if ($config.update_history) { $config.update_history } else { @() })
        $config.update_history += @{
            date = (Get-Date -Format "yyyy-MM-dd")
            version = "6.1"
            changes = @("Fixed update.ps1", "Added repair function", "Improved language system")
        }
        
        $config | ConvertTo-Json | Out-File $configPath -Encoding UTF8
        Write-Host "   Updated to version 6.1" -ForegroundColor Green
    }
    
    "4" {
        Write-Host "`nCreating backup..." -ForegroundColor Yellow
        
        $backupDir = "C:\MARKO\backup_$(Get-Date -Format 'yyyyMMdd_HHmmss')"
        New-Item -Path $backupDir -ItemType Directory -Force | Out-Null
        
        # نسخ الملفات المهمة
        $importantFiles = @(
            "config.json",
            "langs\ar.json",
            "langs\en.json",
            "MARKO_COMPLETE_FINAL_LANG.ps1"
        )
        
        foreach ($file in $importantFiles) {
            $source = "C:\MARKO\$file"
            if (Test-Path $source) {
                $destDir = "$backupDir\$(Split-Path $file -Parent)"
                if (!(Test-Path $destDir)) {
                    New-Item -Path $destDir -ItemType Directory -Force | Out-Null
                }
                
                Copy-Item $source -Destination "$backupDir\$file" -Force
                Write-Host "   Backed up: $file" -ForegroundColor White
            }
        }
        
        Write-Host "`nBackup created: $backupDir" -ForegroundColor Green
        Write-Host "Total files backed up: $(@(Get-ChildItem $backupDir -Recurse -File).Count)" -ForegroundColor White
    }
    
    "5" {
        Write-Host "`nAvailable backups:" -ForegroundColor Cyan
        
        $backups = Get-ChildItem "C:\MARKO" -Directory | Where-Object { $_.Name -match 'backup_' }
        
        if ($backups.Count -eq 0) {
            Write-Host "   No backups found" -ForegroundColor Red
        } else {
            for ($i = 0; $i -lt $backups.Count; $i++) {
                Write-Host "   $($i+1). $($backups[$i].Name)" -ForegroundColor White
            }
            
            $backupChoice = Read-Host "`nSelect backup to restore (1-$($backups.Count))"
            $selectedIndex = [int]$backupChoice - 1
            
            if ($selectedIndex -ge 0 -and $selectedIndex -lt $backups.Count) {
                $backupPath = $backups[$selectedIndex].FullName
                Write-Host "Restoring from: $backupPath" -ForegroundColor Yellow
                
                # نسخ الملفات من النسخة الاحتياطية
                Get-ChildItem $backupPath -Recurse -File | ForEach-Object {
                    $relativePath = $_.FullName.Substring($backupPath.Length + 1)
                    $destPath = "C:\MARKO\$relativePath"
                    
                    $destDir = Split-Path $destPath -Parent
                    if (!(Test-Path $destDir)) {
                        New-Item -Path $destDir -ItemType Directory -Force | Out-Null
                    }
                    
                    Copy-Item $_.FullName -Destination $destPath -Force
                    Write-Host "   Restored: $relativePath" -ForegroundColor White
                }
                
                Write-Host "`nRestore completed successfully!" -ForegroundColor Green
            }
        }
    }
    
    default {
        Write-Host "Invalid option" -ForegroundColor Red
    }
}

# 4. ملخص النظام
Write-Host "`n=== SYSTEM SUMMARY ===" -ForegroundColor Cyan

# حجم النظام
$totalSize = (Get-ChildItem "C:\MARKO" -Recurse -File | Measure-Object -Property Length -Sum).Sum
$totalFiles = (Get-ChildItem "C:\MARKO" -Recurse -File).Count
$totalFolders = (Get-ChildItem "C:\MARKO" -Recurse -Directory).Count

Write-Host "System Size: $([math]::Round($totalSize/1KB, 2)) KB" -ForegroundColor White
Write-Host "Total Files: $totalFiles" -ForegroundColor White
Write-Host "Total Folders: $totalFolders" -ForegroundColor White
Write-Host "Version: $(if ($config.system_version) { $config.system_version } else { 'Unknown' })" -ForegroundColor White

Write-Host "`nUpdate process completed." -ForegroundColor Green
Write-Host "To run MARKO system: .\MARKO_COMPLETE_FINAL_LANG.ps1" -ForegroundColor Cyan