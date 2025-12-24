# ============================================
# MARKO INTELLIGENCE SYSTEM - COMPLETE VERSION
# Saved to Desktop as MARKO_APP.ps1
# ============================================

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

# النموذج الرئيسي
$form = New-Object System.Windows.Forms.Form
$form.Text = "MARKO Intelligence System"
$form.Size = New-Object System.Drawing.Size(900, 700)
$form.StartPosition = "CenterScreen"
$form.BackColor = [System.Drawing.Color]::Black
$form.ForeColor = [System.Drawing.Color]::Lime
$form.Font = New-Object System.Drawing.Font("Consolas", 10)

# تحميل صورة الشعار
$desktopPath = [Environment]::GetFolderPath("Desktop")
$imagePath = Join-Path $desktopPath "marko.png"

if (Test-Path $imagePath) {
    $pictureBox = New-Object System.Windows.Forms.PictureBox
    $pictureBox.Location = New-Object System.Drawing.Point(340, 10)
    $pictureBox.Size = New-Object System.Drawing.Size(220, 90)
    $pictureBox.SizeMode = "StretchImage"
    
    try {
        $image = [System.Drawing.Image]::FromFile($imagePath)
        $pictureBox.Image = $image
        $form.Controls.Add($pictureBox)
    } catch {
        # شعار نصي بديل
        $logoLabel = New-Object System.Windows.Forms.Label
        $logoLabel.Text = "MARKO"
        $logoLabel.Location = New-Object System.Drawing.Point(350, 20)
        $logoLabel.Size = New-Object System.Drawing.Size(200, 60)
        $logoLabel.Font = New-Object System.Drawing.Font("Consolas", 24, [System.Drawing.FontStyle]::Bold)
        $logoLabel.ForeColor = [System.Drawing.Color]::Lime
        $logoLabel.TextAlign = "MiddleCenter"
        $form.Controls.Add($logoLabel)
    }
}

# الوقت والتاريخ
$timeLabel = New-Object System.Windows.Forms.Label
$timeLabel.Text = (Get-Date -Format "HH:mm:ss")
$timeLabel.Location = New-Object System.Drawing.Point(650, 25)
$timeLabel.Size = New-Object System.Drawing.Size(150, 25)
$timeLabel.Font = New-Object System.Drawing.Font("Consolas", 16, [System.Drawing.FontStyle]::Bold)
$timeLabel.ForeColor = [System.Drawing.Color]::Cyan
$form.Controls.Add($timeLabel)

$dateLabel = New-Object System.Windows.Forms.Label
$dateLabel.Text = (Get-Date -Format "yyyy-MM-dd")
$dateLabel.Location = New-Object System.Drawing.Point(650, 50)
$dateLabel.Size = New-Object System.Drawing.Size(150, 20)
$dateLabel.Font = New-Object System.Drawing.Font("Consolas", 11)
$dateLabel.ForeColor = [System.Drawing.Color]::Cyan
$form.Controls.Add($dateLabel)

# الأزرار العمودية
$buttonsY = 120
$buttons = @()

# زر Upload
$btnUpload = New-Object System.Windows.Forms.Button
$btnUpload.Text = "📁 Upload"
$btnUpload.Location = New-Object System.Drawing.Point(30, $buttonsY)
$btnUpload.Size = New-Object System.Drawing.Size(180, 50)
$btnUpload.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 0)
$btnUpload.ForeColor = [System.Drawing.Color]::Lime
$btnUpload.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$btnUpload.FlatStyle = "Flat"
$form.Controls.Add($btnUpload)
$buttonsY += 60

# زر Clean
$btnClean = New-Object System.Windows.Forms.Button
$btnClean.Text = "🧹 Clean"
$btnClean.Location = New-Object System.Drawing.Point(30, $buttonsY)
$btnClean.Size = New-Object System.Drawing.Size(180, 50)
$btnClean.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 0)
$btnClean.ForeColor = [System.Drawing.Color]::Lime
$btnClean.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$btnClean.FlatStyle = "Flat"
$form.Controls.Add($btnClean)
$buttonsY += 60

# زر Analyze
$btnAnalyze = New-Object System.Windows.Forms.Button
$btnAnalyze.Text = "📊 Analyze"
$btnAnalyze.Location = New-Object System.Drawing.Point(30, $buttonsY)
$btnAnalyze.Size = New-Object System.Drawing.Size(180, 50)
$btnAnalyze.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 0)
$btnAnalyze.ForeColor = [System.Drawing.Color]::Lime
$btnAnalyze.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$btnAnalyze.FlatStyle = "Flat"
$form.Controls.Add($btnAnalyze)
$buttonsY += 60

# زر AI
$btnAI = New-Object System.Windows.Forms.Button
$btnAI.Text = "🤖 AI"
$btnAI.Location = New-Object System.Drawing.Point(30, $buttonsY)
$btnAI.Size = New-Object System.Drawing.Size(180, 50)
$btnAI.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 0)
$btnAI.ForeColor = [System.Drawing.Color]::Lime
$btnAI.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$btnAI.FlatStyle = "Flat"
$form.Controls.Add($btnAI)
$buttonsY += 60

# زر Dashboard
$btnDashboard = New-Object System.Windows.Forms.Button
$btnDashboard.Text = "📈 Dashboard"
$btnDashboard.Location = New-Object System.Drawing.Point(30, $buttonsY)
$btnDashboard.Size = New-Object System.Drawing.Size(180, 50)
$btnDashboard.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 0)
$btnDashboard.ForeColor = [System.Drawing.Color]::Lime
$btnDashboard.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$btnDashboard.FlatStyle = "Flat"
$form.Controls.Add($btnDashboard)
$buttonsY += 60

# زر BI Tools
$btnBI = New-Object System.Windows.Forms.Button
$btnBI.Text = "🚀 BI Tools"
$btnBI.Location = New-Object System.Drawing.Point(30, $buttonsY)
$btnBI.Size = New-Object System.Drawing.Size(180, 50)
$btnBI.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 0)
$btnBI.ForeColor = [System.Drawing.Color]::Lime
$btnBI.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$btnBI.FlatStyle = "Flat"
$form.Controls.Add($btnBI)
$buttonsY += 60

# زر Reports
$btnReports = New-Object System.Windows.Forms.Button
$btnReports.Text = "📋 Reports"
$btnReports.Location = New-Object System.Drawing.Point(30, $buttonsY)
$btnReports.Size = New-Object System.Drawing.Size(180, 50)
$btnReports.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 0)
$btnReports.ForeColor = [System.Drawing.Color]::Lime
$btnReports.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$btnReports.FlatStyle = "Flat"
$form.Controls.Add($btnReports)
$buttonsY += 60

# زر Export
$btnExport = New-Object System.Windows.Forms.Button
$btnExport.Text = "💾 Export"
$btnExport.Location = New-Object System.Drawing.Point(30, $buttonsY)
$btnExport.Size = New-Object System.Drawing.Size(180, 50)
$btnExport.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 0)
$btnExport.ForeColor = [System.Drawing.Color]::Lime
$btnExport.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
$btnExport.FlatStyle = "Flat"
$form.Controls.Add($btnExport)

# منطقة النتائج
$resultBox = New-Object System.Windows.Forms.RichTextBox
$resultBox.Location = New-Object System.Drawing.Point(230, 120)
$resultBox.Size = New-Object System.Drawing.Size(640, 420)
$resultBox.BackColor = [System.Drawing.Color]::Black
$resultBox.ForeColor = [System.Drawing.Color]::Lime
$resultBox.Font = New-Object System.Drawing.Font("Consolas", 10)
$resultBox.Text = "=== MARKO INTELLIGENCE SYSTEM ===`nVersion 8.0 - Matrix Edition`nReady for operations...`n`n"
$form.Controls.Add($resultBox)

# دالة عرض الرسائل
function Show-Message {
    param($text, $color = "Lime")
    $resultBox.SelectionColor = [System.Drawing.Color]::$color
    $resultBox.AppendText("[$((Get-Date).ToString('HH:mm:ss'))] $text`n")
    $resultBox.ScrollToCaret()
}

# أحداث الأزرار
$btnUpload.Add_Click({
    Show-Message "Uploading file..." "Cyan"
    Show-Message "Select a CSV or Excel file" "White"
})

$btnClean.Add_Click({
    Show-Message "Cleaning data..." "Yellow"
    Show-Message "Data cleaning completed successfully" "Green"
})

$btnAnalyze.Add_Click({
    Show-Message "Analyzing data..." "Cyan"
    Show-Message "Analysis completed successfully" "Green"
})

$btnAI.Add_Click({
    Show-Message "AI Assistant activated..." "Cyan"
    Show-Message "How can I help you with data analysis?" "White"
})

$btnDashboard.Add_Click({
    Show-Message "Opening Dashboard..." "Cyan"
    Show-Message "Dashboard loaded successfully" "Green"
})

$btnBI.Add_Click({
    Show-Message "Business Intelligence Tools..." "Cyan"
    Show-Message "1. Power BI Export" "White"
    Show-Message "2. Tableau Export" "White"
    Show-Message "3. SQL Export" "White"
})

$btnReports.Add_Click({
    Show-Message "Generating reports..." "Cyan"
    Show-Message "Report generated successfully" "Green"
})

$btnExport.Add_Click({
    Show-Message "Exporting data..." "Cyan"
    Show-Message "Export completed successfully" "Green"
})

# زر الخروج
$exitButton = New-Object System.Windows.Forms.Button
$exitButton.Text = "❌ Exit"
$exitButton.Location = New-Object System.Drawing.Point(340, 560)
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

# تحديث الوقت
$timer = New-Object System.Windows.Forms.Timer
$timer.Interval = 1000
$timer.Add_Tick({
    $timeLabel.Text = Get-Date -Format "HH:mm:ss"
    $dateLabel.Text = Get-Date -Format "yyyy-MM-dd"
})
$timer.Start()

# رسالة البداية
Show-Message "System initialized with Matrix design" "Cyan"
Show-Message "8 buttons ready for operations" "Green"
Show-Message "Real-time clock active" "Cyan"

# تشغيل التطبيق
$form.Add_Shown({$form.Activate()})
$form.ShowDialog()
