Write-Host "╔══════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║        🚀 MARKO CONTROL CENTER      ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""

$options = @"
[1] 📊 Launch Dashboard (Charts)
[2] 🖼️ Launch Logo App  
[3] ⚡ Create Desktop Shortcut
[4] 🔄 Update System
[5] 🚪 Exit
"@

Write-Host $options -ForegroundColor Cyan
Write-Host ""

$choice = Read-Host "Select (1-5)"

switch ($choice) {
    "1" { 
        Write-Host "Launching Dashboard..." -ForegroundColor Yellow
        & "C:\MARKO\marko_env\Scripts\python.exe" "C:\MARKO\marko_simple.py"
    }
    "2" { 
        Write-Host "Launching Logo App..." -ForegroundColor Yellow
        & "C:\MARKO\marko_env\Scripts\python.exe" "C:\MARKO\marko_simple.py"
    }
    "3" { 
        Write-Host "Creating shortcut..." -ForegroundColor Yellow
        $shortcut = "C:\Users\$env:USERNAME\Desktop\MARKO.lnk"
        $WshShell = New-Object -ComObject WScript.Shell
        $sc = $WshShell.CreateShortcut($shortcut)
        $sc.TargetPath = "powershell.exe"
        $sc.Arguments = '-NoExit -Command "cd C:\MARKO; .\MARKO_CONTROL.ps1"'
        $sc.Save()
        Write-Host "✅ Shortcut created on Desktop" -ForegroundColor Green
        pause
    }
    "4" { 
        Write-Host "Updating..." -ForegroundColor Yellow
        & "C:\MARKO\marko_env\Scripts\python.exe" -m pip install --upgrade pandas PyQt5 PyQtChart
        Write-Host "✅ Updated" -ForegroundColor Green
        pause
    }
    "5" { exit }
    default { Write-Host "Invalid" -ForegroundColor Red; pause }
}
