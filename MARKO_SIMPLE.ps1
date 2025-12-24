# Simple MARKO System that works
Clear-Host
Write-Host "MARKO System Loading..."
Start-Sleep -Seconds 1

while ($true) {
    Clear-Host
    Write-Host "======== MARKO ========"
    Write-Host "1. Upload File"
    Write-Host "2. Show Dashboard"
    Write-Host "3. Create Report"
    Write-Host "4. AI Assistant"
    Write-Host "5. Exit"
    Write-Host "======================"
    
    $choice = Read-Host "Choose (1-5)"
    
    if ($choice -eq "1") {
        Clear-Host
        Write-Host "=== UPLOAD FILE ==="
        $file = Read-Host "File path"
        if (Test-Path $file) {
            Write-Host "File uploaded"
        } else {
            Write-Host "File not found"
        }
        Read-Host "Press Enter"
    }
    elseif ($choice -eq "2") {
        Clear-Host
        Write-Host "=== DASHBOARD ==="
        Write-Host "Time: $(Get-Date)"
        Write-Host "Sales: 100,000"
        Read-Host "Press Enter"
    }
    elseif ($choice -eq "3") {
        Clear-Host
        Write-Host "=== CREATE REPORT ==="
        "Report created" | Out-File "report.txt"
        Write-Host "Report created"
        Read-Host "Press Enter"
    }
    elseif ($choice -eq "4") {
        Clear-Host
        Write-Host "=== AI ASSISTANT ==="
        $q = Read-Host "Ask question"
        Write-Host "Answer: 15% growth"
        Read-Host "Press Enter"
    }
    elseif ($choice -eq "5") {
        Write-Host "Goodbye!"
        exit
    }
    else {
        Write-Host "Wrong choice"
        Start-Sleep -Seconds 1
    }
}
