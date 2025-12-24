# MARKO SYSTEM FINAL COMPLETE WITH LANGUAGES
# C:\MARKO\MARKO_COMPLETE_FINAL_LANG.ps1

Write-Host "=== MARKO INTELLIGENCE SYSTEM ===" -ForegroundColor Green
Write-Host "Loading complete system..." -ForegroundColor Cyan

# ===== Language System =====
Write-Host "Loading language system..." -ForegroundColor Cyan

# Create system folders
$markoFolders = @("C:\MARKO", "C:\MARKO\langs", "C:\MARKO\data", "C:\MARKO\reports", "C:\MARKO\data\cleaned")
foreach ($folder in $markoFolders) {
    if (!(Test-Path $folder)) {
        New-Item -Path $folder -ItemType Directory -Force | Out-Null
        Write-Host "Created folder: $folder" -ForegroundColor Yellow
    }
}

# Create config file
$configPath = "C:\MARKO\config.json"
if (!(Test-Path $configPath)) {
    $defaultConfig = @{
        language = "ar"
        available_languages = @("ar", "en")
        system_version = "6.0"
        last_startup = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
    } | ConvertTo-Json
    $defaultConfig | Out-File -FilePath $configPath -Encoding UTF8
    Write-Host "Created config file: $configPath" -ForegroundColor Green
}

# Load settings
$config = Get-Content $configPath | ConvertFrom-Json
$currentLang = $config.language

# Create language files
$arabicContent = @{
    app_title = "System Title Arabic"
    upload = "Upload File"
    clean = "Clean Data"
    analyze = "Analyze Data"
    ai = "AI Assistant"
    dashboard = "Dashboard"
    exit = "Exit System"
    welcome = "Welcome Message"
    ready = "Ready"
    processing = "Processing"
    success = "Success"
    error = "Error"
} | ConvertTo-Json

$englishContent = @{
    app_title = "MARKO - Intelligent Data Analysis System"
    upload = "Upload File"
    clean = "Clean Data"
    analyze = "Analyze Data"
    ai = "AI Assistant"
    dashboard = "Dashboard"
    exit = "Exit System"
    welcome = "Welcome to Intelligent Data Analysis System"
    ready = "Ready for operations"
    processing = "Processing..."
    success = "Success"
    error = "Error"
} | ConvertTo-Json

$arabicContent | Out-File -FilePath "C:\MARKO\langs\ar.json" -Encoding UTF8
$englishContent | Out-File -FilePath "C:\MARKO\langs\en.json" -Encoding UTF8

# Load current language texts
if ($currentLang -eq "ar") {
    $langTexts = $arabicContent | ConvertFrom-Json
} else {
    $langTexts = $englishContent | ConvertFrom-Json
}

Write-Host "Language system loaded: $currentLang" -ForegroundColor Green
# ===== End Language System =====

# 1. Load libraries
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

# 2. Create main form
$form = New-Object System.Windows.Forms.Form
$form.Text = $langTexts.app_title
$form.Size = New-Object System.Drawing.Size(900, 700)
$form.StartPosition = "CenterScreen"
$form.BackColor = [System.Drawing.Color]::Black
$form.ForeColor = [System.Drawing.Color]::Lime
$form.Font = New-Object System.Drawing.Font("Consolas", 10)
$form.ControlBox = $true
$form.MinimizeBox = $true
$form.MaximizeBox = $true

# 3. Logo (Image from Desktop)
$logoPath = "$env:USERPROFILE\Desktop\marko.png"
if (Test-Path $logoPath) {
    try {
        $logoImage = [System.Drawing.Image]::FromFile($logoPath)
        $logoPicture = New-Object System.Windows.Forms.PictureBox
        $logoPicture.Location = New-Object System.Drawing.Point(350, 20)
        $logoPicture.Size = New-Object System.Drawing.Size(200, 60)
        $logoPicture.SizeMode = "StretchImage"
        $logoPicture.Image = $logoImage
        $logoPicture.BackColor = [System.Drawing.Color]::Transparent
        $form.Controls.Add($logoPicture)
        Write-Host "Logo loaded from: $logoPath" -ForegroundColor Green
    }
    catch {
        $logoLabel = New-Object System.Windows.Forms.Label
        $logoLabel.Text = "MARKO"
        $logoLabel.Location = New-Object System.Drawing.Point(350, 20)
        $logoLabel.Size = New-Object System.Drawing.Size(200, 60)
        $logoLabel.Font = New-Object System.Drawing.Font("Consolas", 24, [System.Drawing.FontStyle]::Bold)
        $logoLabel.ForeColor = [System.Drawing.Color]::Lime
        $logoLabel.TextAlign = "MiddleCenter"
        $form.Controls.Add($logoLabel)
        Write-Host "Using text logo (image error)" -ForegroundColor Yellow
    }
} else {
    $logoLabel = New-Object System.Windows.Forms.Label
    $logoLabel.Text = "MARKO"
    $logoLabel.Location = New-Object System.Drawing.Point(350, 20)
    $logoLabel.Size = New-Object System.Drawing.Size(200, 60)
    $logoLabel.Font = New-Object System.Drawing.Font("Consolas", 24, [System.Drawing.FontStyle]::Bold)
    $logoLabel.ForeColor = [System.Drawing.Color]::Lime
    $logoLabel.TextAlign = "MiddleCenter"
    $form.Controls.Add($logoLabel)
    Write-Host "Logo image not found: $logoPath" -ForegroundColor Yellow
}

# 4. Language button
$langButton = New-Object System.Windows.Forms.Button
$langButton.Text = if ($currentLang -eq "ar") { "English" } else { "Arabic" }
$langButton.Location = New-Object System.Drawing.Point(20, 20)
$langButton.Size = New-Object System.Drawing.Size(80, 30)
$langButton.BackColor = [System.Drawing.Color]::DarkBlue
$langButton.ForeColor = [System.Drawing.Color]::White
$langButton.Font = New-Object System.Drawing.Font("Consolas", 9)
$langButton.FlatStyle = "Flat"
$form.Controls.Add($langButton)

# 5. Time and Date
$timeLabel = New-Object System.Windows.Forms.Label
$timeLabel.Text = Get-Date -Format "HH:mm:ss"
$timeLabel.Location = New-Object System.Drawing.Point(700, 30)
$timeLabel.Size = New-Object System.Drawing.Size(150, 25)
$timeLabel.Font = New-Object System.Drawing.Font("Consolas", 14, [System.Drawing.FontStyle]::Bold)
$timeLabel.ForeColor = [System.Drawing.Color]::Lime
$form.Controls.Add($timeLabel)

$dateLabel = New-Object System.Windows.Forms.Label
$dateLabel.Text = Get-Date -Format "yyyy-MM-dd"
$dateLabel.Location = New-Object System.Drawing.Point(700, 55)
$dateLabel.Size = New-Object System.Drawing.Size(150, 20)
$dateLabel.Font = New-Object System.Drawing.Font("Consolas", 10)
$dateLabel.ForeColor = [System.Drawing.Color]::Lime
$form.Controls.Add($dateLabel)

# 6. Main buttons
$buttonTexts = @(
    "📁 $($langTexts.upload)",
    "🧹 $($langTexts.clean)",
    "📊 $($langTexts.analyze)",
    "🤖 $($langTexts.ai)",
    "📈 $($langTexts.dashboard)"
)

$mainButtons = @()
for ($i = 0; $i -lt 5; $i++) {
    $btn = New-Object System.Windows.Forms.Button
    $btn.Text = $buttonTexts[$i]
    $btn.Location = New-Object System.Drawing.Point((50 + ($i * 170)), 100)
    $btn.Size = New-Object System.Drawing.Size(160, 60)
    $btn.BackColor = [System.Drawing.Color]::FromArgb(255, 0, 40, 0)
    $btn.ForeColor = [System.Drawing.Color]::Lime
    $btn.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
    $btn.FlatStyle = "Flat"
    $form.Controls.Add($btn)
    $mainButtons += $btn
}

# 7. Results area
$resultBox = New-Object System.Windows.Forms.RichTextBox
$resultBox.Location = New-Object System.Drawing.Point(50, 180)
$resultBox.Size = New-Object System.Drawing.Size(800, 400)
$resultBox.BackColor = [System.Drawing.Color]::Black
$resultBox.ForeColor = [System.Drawing.Color]::Lime
$resultBox.Font = New-Object System.Drawing.Font("Consolas", 10)
$resultBox.Text = "=== $($langTexts.app_title) ===`nVersion 6.0`n$($langTexts.welcome)`n$($langTexts.ready)`n`n"
$form.Controls.Add($resultBox)

# 8. Message function
function Show-Message {
    param($text, $color = "Lime")
    $resultBox.SelectionColor = [System.Drawing.Color]::$color
    $resultBox.AppendText("[$((Get-Date).ToString('HH:mm:ss'))] $text`n")
    $resultBox.ScrollToCaret()
}

# 9. Exit button
$exitButton = New-Object System.Windows.Forms.Button
$exitButton.Text = "❌ $($langTexts.exit)"
$exitButton.Location = New-Object System.Drawing.Point(350, 600)
$exitButton.Size = New-Object System.Drawing.Size(200, 40)
$exitButton.BackColor = [System.Drawing.Color]::DarkRed
$exitButton.ForeColor = [System.Drawing.Color]::White
$exitButton.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$exitButton.FlatStyle = "Flat"
$exitButton.Add_Click({
    Show-Message "Shutting down MARKO System..." "Yellow"
    Start-Sleep -Milliseconds 500
    $form.Close()
})
$form.Controls.Add($exitButton)

# 10. Time update
$timer = New-Object System.Windows.Forms.Timer
$timer.Interval = 1000
$timer.Add_Tick({
    $timeLabel.Text = Get-Date -Format "HH:mm:ss"
    $dateLabel.Text = Get-Date -Format "yyyy-MM-dd"
})
$timer.Start()

# ===== Language button events =====
$langButton.Add_Click({
    $newLang = if ($currentLang -eq "ar") { "en" } else { "ar" }
    
    $config.language = $newLang
    $config | ConvertTo-Json | Out-File -FilePath $configPath -Encoding UTF8
    
    $langFile = "C:\MARKO\langs\$newLang.json"
    if (Test-Path $langFile) {
        $newTexts = Get-Content $langFile | ConvertFrom-Json
    } else {
        $newTexts = if ($newLang -eq "ar") { $arabicContent | ConvertFrom-Json } else { $englishContent | ConvertFrom-Json }
    }
    
    $form.Text = $newTexts.app_title
    $mainButtons[0].Text = "📁 $($newTexts.upload)"
    $mainButtons[1].Text = "🧹 $($newTexts.clean)"
    $mainButtons[2].Text = "📊 $($newTexts.analyze)"
    $mainButtons[3].Text = "🤖 $($newTexts.ai)"
    $mainButtons[4].Text = "📈 $($newTexts.dashboard)"
    $exitButton.Text = "❌ $($newTexts.exit)"
    $langButton.Text = if ($newLang -eq "ar") { "English" } else { "Arabic" }
    
    $script:currentLang = $newLang
    $script:langTexts = $newTexts
    $resultBox.Text = "=== $($newTexts.app_title) ===`nVersion 6.0`n$($newTexts.welcome)`n$($newTexts.ready)`n`n"
    
    Show-Message "Language changed to: $newLang" "Cyan"
    Show-Message "Interface updated successfully" "Green"
})

# ===== Button events =====

# UPLOAD button
$mainButtons[0].Add_Click({
    Show-Message "$($langTexts.upload)..." "Cyan"
    
    $dialog = New-Object System.Windows.Forms.OpenFileDialog
    $dialog.Filter = "CSV Files (*.csv)|*.csv|Excel Files (*.xlsx)|*.xlsx|All Files (*.*)|*.*"
    $dialog.InitialDirectory = [Environment]::GetFolderPath("Desktop")
    
    if ($dialog.ShowDialog() -eq "OK") {
        $file = Get-Item $dialog.FileName
        
        if (!(Test-Path "C:\MARKO\data")) {
            New-Item -Path "C:\MARKO\data" -ItemType Directory -Force
        }
        
        $dest = "C:\MARKO\data\$($file.Name)"
        Copy-Item $file.FullName -Destination $dest -Force
        
        $fileSizeMB = [math]::Round($file.Length/1MB, 2)
        Show-Message "Uploaded: $($file.Name) ($fileSizeMB MB)" "Green"
        Show-Message "Saved to: $dest" "Cyan"
    }
})

# CLEAN button
$mainButtons[1].Add_Click({
    Show-Message "$($langTexts.clean)..." "Yellow"
    
    $files = Get-ChildItem "C:\MARKO\data" -Filter *.csv | Select-Object -First 1
    if ($files) {
        Show-Message "$($langTexts.processing): $($files.Name)" "Cyan"
        
        try {
            $cleanDir = "C:\MARKO\data\cleaned"
            if (!(Test-Path $cleanDir)) { 
                New-Item -Path $cleanDir -ItemType Directory -Force 
            }
            
            $data = Import-Csv $files.FullName
            $original = $data.Count
            
            Show-Message "Original rows: $original" "White"
            
            $cleanFile = "$cleanDir\cleaned_$(Get-Date -Format 'yyyyMMdd_HHmmss').csv"
            $data | Export-Csv $cleanFile -NoTypeInformation
            
            Show-Message "$($langTexts.clean): $original rows saved" "Green"
            Show-Message "Saved to: cleaned_data.csv" "Cyan"
        }
        catch {
            Show-Message "$($langTexts.error): $_" "Red"
        }
    }
    else {
        Show-Message "No CSV files found. Upload files first." "Red"
    }
})

# ANALYZE button - Comprehensive Analysis
$mainButtons[2].Add_Click({
    Show-Message "$($langTexts.analyze)..." "Cyan"
    
    $cleanFiles = Get-ChildItem "C:\MARKO\data\cleaned" -Filter *.csv | Sort-Object LastWriteTime -Descending
    $cleanFile = if ($cleanFiles) { $cleanFiles[0].FullName } else { $null }
    
    if ($cleanFile -and (Test-Path $cleanFile)) {
        try {
            $data = Import-Csv $cleanFile
            $total = $data.Count
            
            Show-Message "Analysis Results:" "Lime"
            Show-Message "═════════════════════════════════" "White"
            Show-Message "File: $(Split-Path $cleanFile -Leaf)" "Green"
            Show-Message "Total Rows Analyzed: $total" "Green"
            Show-Message "Analysis Timestamp: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" "Cyan"
            
            if ($total -gt 0) {
                $sampleRow = $data[0]
                $columns = $sampleRow.PSObject.Properties.Name
                $columnCount = $columns.Count
                
                Show-Message "`nCOMPREHENSIVE COLUMN ANALYSIS (ALL COLUMNS):" "Cyan"
                Show-Message "Total Columns: $columnCount" "Green"
                
                $columnAnalysis = @()
                foreach ($col in $columns) {
                    $colValues = $data | Select-Object -ExpandProperty $col
                    $uniqueCount = ($colValues | Select-Object -Unique).Count
                    $nullCount = ($colValues | Where-Object { [string]::IsNullOrWhiteSpace($_) }).Count
                    $nullPercentage = if ($total -gt 0) { [math]::Round(($nullCount/$total)*100,1) } else { 0 }
                    
                    $columnAnalysis += "  • $col : Unique=$uniqueCount, Empty=$nullCount ($nullPercentage%)"
                }
                
                foreach ($analysis in $columnAnalysis) {
                    Show-Message $analysis "White"
                }
                
                Show-Message "  Total columns analyzed: $($columnAnalysis.Count)" "Green"
                
                $reportDir = "C:\MARKO\reports"
                if (!(Test-Path $reportDir)) {
                    New-Item -Path $reportDir -ItemType Directory -Force | Out-Null
                }
                
                $reportName = "full_analysis_$(Get-Date -Format 'yyyyMMdd_HHmmss').txt"
                $reportPath = Join-Path $reportDir $reportName
                
                $reportContent = "MARKO COMPREHENSIVE ANALYSIS REPORT - ALL ROWS"
                $reportContent += "`n=============================================="
                $reportContent += "`nGenerated: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
                $reportContent += "`nFile: $(Split-Path $cleanFile -Leaf)"
                $reportContent += "`nTotal Rows: $total"
                $reportContent += "`nTotal Columns: $columnCount"
                $reportContent += "`nLanguage: $currentLang"
                $reportContent += "`n"
                $reportContent += "`nCOLUMN ANALYSIS:"
                $reportContent += "`n$($columnAnalysis -join "`n")"
                $reportContent += "`n"
                $reportContent += "`nANALYSIS COMPLETED SUCCESSFULLY"
                
                $reportContent | Out-File -FilePath $reportPath -Encoding UTF8
                Show-Message "`nReport saved: $reportPath" "Green"
            }
            
            Show-Message "`n$($langTexts.analyze) completed successfully!" "Green"
            Show-Message "Total rows processed: $total" "Lime"
        }
        catch {
            Show-Message "$($langTexts.error) reading data: $_" "Red"
        }
    }
    else {
        Show-Message "Run cleaning first or upload data" "Yellow"
    }
})

# ===== Run System =====

Write-Host "System interface created with language: $currentLang" -ForegroundColor Green
Write-Host "Launching MARKO System..." -ForegroundColor Cyan

Show-Message "=== $($langTexts.app_title) ===" "Cyan"
Show-Message "Version 6.0 - $($langTexts.welcome)" "Lime"
Show-Message "Language: $currentLang" "Green"
Show-Message "System initialized successfully" "Green"
Show-Message "═══════════════════════════════════════════════" "White"

$form.Add_Shown({$form.Activate()})
$form.ShowDialog()

Write-Host "MARKO System shutdown completed." -ForegroundColor Green

# ===== إضافة BI Tools =====

# زر BI Tools
$biButton = New-Object System.Windows.Forms.Button
$biButton.Text = "🚀 BI Tools"
$biButton.BackColor = [System.Drawing.Color]::FromArgb(41, 128, 185)
$biButton.ForeColor = [System.Drawing.Color]::White
$biButton.Font = New-Object System.Drawing.Font("Arial", 10, [System.Drawing.FontStyle]::Bold)
$biButton.Size = New-Object System.Drawing.Size(150, 40)
$biButton.Location = New-Object System.Drawing.Point(650, 360)
$biButton.FlatStyle = "Flat"

$biButton.Add_Click({
    Show-Message "Business Intelligence Tools:" "Cyan"
    Show-Message "1. Power BI Export" "White"
    Show-Message "2. Tableau Export" "White"
    Show-Message "3. SQL Export" "White"
    Show-Message "📁 الملفات في: C:\MARKO\exports\" "Green"
})

$form.Controls.Add($biButton)





# ===== BI Tools Addition =====
$biButton = New-Object System.Windows.Forms.Button
$biButton.Text = "BI Tools"
$biButton.BackColor = [System.Drawing.Color]::Blue
$biButton.ForeColor = [System.Drawing.Color]::White
$biButton.Size = New-Object System.Drawing.Size(150, 40)
$biButton.Location = New-Object System.Drawing.Point(650, 360)

$biButton.Add_Click({
    Show-Message "BI Tools: تصدير البيانات" "Cyan"
})

$form.Controls.Add($biButton)
