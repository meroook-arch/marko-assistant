# MARKO_ALTERNATIVE_FIX.ps1
# تشغيل هذا إذا استمرت المشكلة

$appPath = "C:\MARKO\MARKO_COMPLETE_FINAL_LANG.ps1"
$lines = Get-Content $appPath

$newLines = @()
foreach ($line in $lines) {
    # استبدال Create-Button بكود مباشر
    if ($line -match '\$(\w+) = Create-Button "([^"]+)" (\d+) (\d+) (\d+) (\d+) "([^"]+)"') {
        $btnName = $matches[1]
        $text = $matches[2]
        $x = $matches[3]
        $y = $matches[4]
        $width = $matches[5]
        $height = $matches[6]
        $color = $matches[7]
        
        $directCode = @"
`$$btnName = New-Object System.Windows.Forms.Button
`$$btnName.Text = "$text"
`$$btnName.Location = New-Object System.Drawing.Point($x, $y)
`$$btnName.Size = New-Object System.Drawing.Size($width, $height)
`$$btnName.BackColor = [System.Drawing.Color]::$color
`$$btnName.ForeColor = [System.Drawing.Color]::White
`$$btnName.Font = New-Object System.Drawing.Font("Arial", 10, [System.Drawing.FontStyle]::Bold)
`$$btnName.FlatStyle = "Flat"
`$$btnName.FlatAppearance.BorderSize = 0
"@
        
        $newLines += $directCode
    } else {
        $newLines += $line
    }
}

Set-Content -Path $appPath -Value ($newLines -join "`n") -Encoding UTF8
Write-Host "✅ تم استبدال Create-Button بكود مباشر" -ForegroundColor Green
