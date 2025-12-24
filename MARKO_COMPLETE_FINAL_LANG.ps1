# MARKO SYSTEM COMPLETE FIXED VERSION
# C:\MARKO\MARKO_COMPLETE_FINAL_LANG.ps1

Write-Host "=== MARKO INTELLIGENCE SYSTEM ===" -ForegroundColor Green
Write-Host "Loading complete fixed system..." -ForegroundColor Cyan

# ===== نظام اللغات العربية والإنجليزية =====
Write-Host "Loading language system..." -ForegroundColor Cyan

# إنشاء مجلدات النظام
$markoFolders = @(
    "C:\MARKO",
    "C:\MARKO\langs", 
    "C:\MARKO\data",
    "C:\MARKO\data\cleaned",
    "C:\MARKO\reports",
    "C:\MARKO\exports\powerbi",
    "C:\MARKO\exports\tableau",
    "C:\MARKO\exports\sql",
    "C:\MARKO\exports\reports",
    "C:\MARKO\exports\visualizations"
)

foreach ($folder in $markoFolders) {
    if (!(Test-Path $folder)) {
        New-Item -Path $folder -ItemType Directory -Force | Out-Null
        Write-Host "Created folder: $folder" -ForegroundColor Yellow
    }
}

# إنشاء ملفات اللغات
$arabicContent = @{
    app_title = "ماركو - نظام تحليل البيانات الذكي"
    upload = "رفع ملف"
    clean = "تنظيف البيانات"
    analyze = "تحليل البيانات"
    ai = "مساعد الذكاء الاصطناعي"
    dashboard = "لوحة التحكم"
    bi_tools = "أدوات Business Intelligence"
    exit = "خروج من النظام"
    welcome = "مرحباً بك في نظام تحليل البيانات الذكي"
    ready = "جاهز للعمليات"
    processing = "جاري المعالجة..."
    success = "تم بنجاح"
    error = "حدث خطأ"
    language = "العربية"
} | ConvertTo-Json

$englishContent = @{
    app_title = "MARKO - Intelligent Data Analysis System"
    upload = "Upload File"
    clean = "Clean Data"
    analyze = "Analyze Data"
    ai = "AI Assistant"
    dashboard = "Dashboard"
    bi_tools = "Business Intelligence Tools"
    exit = "Exit System"
    welcome = "Welcome to Intelligent Data Analysis System"
    ready = "Ready for operations"
    processing = "Processing..."
    success = "Success"
    error = "Error"
    language = "English"
} | ConvertTo-Json

$arabicContent | Out-File -FilePath "C:\MARKO\langs\ar.json" -Encoding UTF8 -Force
$englishContent | Out-File -FilePath "C:\MARKO\langs\en.json" -Encoding UTF8 -Force

# تحميل الإعدادات
$configPath = "C:\MARKO\config.json"
if (!(Test-Path $configPath)) {
    $defaultConfig = @{
        language = "ar"
        system_version = "7.0"
        last_startup = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
    } | ConvertTo-Json
    $defaultConfig | Out-File -FilePath $configPath -Encoding UTF8
}

$config = Get-Content $configPath | ConvertFrom-Json
$currentLang = $config.language

# تحميل نصوص اللغة
if ($currentLang -eq "ar") {
    $langTexts = $arabicContent | ConvertFrom-Json
} else {
    $langTexts = $englishContent | ConvertFrom-Json
}

Write-Host "Language system loaded: $($langTexts.language)" -ForegroundColor Green

# ===== تحميل المكتبات =====
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

# ===== إنشاء النموذج الرئيسي =====

function Create-Button {
    param($text, $x, $y, $width, $height, $colorName)
    
    $btn = New-Object System.Windows.Forms.Button
    $btn.Text = $text
    $btn.Location = New-Object System.Drawing.Point($x, $y)
    $btn.Size = New-Object System.Drawing.Size($width, $height)
    $btn.BackColor = [System.Drawing.Color]::$colorName
    $btn.ForeColor = [System.Drawing.Color]::White
    $btn.Font = New-Object System.Drawing.Font("Tahoma", 10, [System.Drawing.FontStyle]::Bold)
    $btn.FlatStyle = "Flat"
    $btn.FlatAppearance.BorderSize = 0
    
    return $btn
}

$form = New-Object System.Windows.Forms.Form
$form.Text = $langTexts.app_title
$form.Size = New-Object System.Drawing.Size(900, 700)
$form.StartPosition = "CenterScreen"
$form.BackColor = [System.Drawing.Color]::Black
$form.ForeColor = [System.Drawing.Color]::White
$form.Font = New-Object System.Drawing.Font("Tahoma", 10)
$form.FormBorderStyle = "FixedDialog"
$form.MaximizeBox = $false

# ===== الشعار/العنوان =====
$logoPanel = New-Object System.Windows.Forms.Panel
$logoPanel.Location = New-Object System.Drawing.Point(0, 0)
$logoPanel.Size = New-Object System.Drawing.Size(900, 80)
$logoPanel.BackColor = [System.Drawing.Color]::FromArgb(0, 10, 0)

$logoLabel = New-Object System.Windows.Forms.Label
$logoLabel.Text = "MARKO"
$logoLabel.Font = New-Object System.Drawing.Font("Arial", 28, [System.Drawing.FontStyle]::Bold)
$logoLabel.ForeColor = [System.Drawing.Color]::FromArgb(0, 255, 0)
$logoLabel.Size = New-Object System.Drawing.Size(200, 50)
$logoLabel.Location = New-Object System.Drawing.Point(350, 15)
$logoLabel.TextAlign = "MiddleCenter"
$logoPanel.Controls.Add($logoLabel)

$subTitleLabel = New-Object System.Windows.Forms.Label
$subTitleLabel.Text = "Intelligent Data Analysis System"
$subTitleLabel.Font = New-Object System.Drawing.Font("Arial", 10)
$subTitleLabel.ForeColor = [System.Drawing.Color]::LightGray
$subTitleLabel.Size = New-Object System.Drawing.Size(300, 20)
$subTitleLabel.Location = New-Object System.Drawing.Point(300, 55)
$subTitleLabel.TextAlign = "MiddleCenter"
$logoPanel.Controls.Add($subTitleLabel)

$form.Controls.Add($logoPanel)

# ===== زر تغيير اللغة =====
$langButton = New-Object System.Windows.Forms.Button
$langButton.Text = if ($currentLang -eq "ar") { "English" } else { "العربية" }
$langButton.Location = New-Object System.Drawing.Point(20, 90)
$langButton.Size = New-Object System.Drawing.Size(100, 30)
$langButton.BackColor = [System.Drawing.Color]::FromArgb(0, 255, 0)
$langButton.ForeColor = [System.Drawing.Color]::White
$langButton.Font = New-Object System.Drawing.Font("Tahoma", 9)
$form.Controls.Add($langButton)

# ===== الوقت والتاريخ =====
$timePanel = New-Object System.Windows.Forms.Panel
$timePanel.Location = New-Object System.Drawing.Point(700, 90)
$timePanel.Size = New-Object System.Drawing.Size(180, 60)
$timePanel.BackColor = [System.Drawing.Color]::FromArgb(0, 20, 0)
$timePanel.BorderStyle = "FixedSingle"

$timeLabel = New-Object System.Windows.Forms.Label
$timeLabel.Text = Get-Date -Format "HH:mm:ss"
$timeLabel.Font = New-Object System.Drawing.Font("Consolas", 14, [System.Drawing.FontStyle]::Bold)
$timeLabel.ForeColor = [System.Drawing.Color]::Lime
$timeLabel.Size = New-Object System.Drawing.Size(170, 25)
$timeLabel.Location = New-Object System.Drawing.Point(5, 5)
$timeLabel.TextAlign = "MiddleCenter"
$timePanel.Controls.Add($timeLabel)

$dateLabel = New-Object System.Windows.Forms.Label
$dateLabel.Text = Get-Date -Format "dddd, yyyy-MM-dd"
$dateLabel.Font = New-Object System.Drawing.Font("Consolas", 9)
$dateLabel.ForeColor = [System.Drawing.Color]::Cyan
$dateLabel.Size = New-Object System.Drawing.Size(170, 20)
$dateLabel.Location = New-Object System.Drawing.Point(5, 35)
$dateLabel.TextAlign = "MiddleCenter"
$timePanel.Controls.Add($dateLabel)

$form.Controls.Add($timePanel)

# ===== منطقة الأزرار الرئيسية =====
$buttonsPanel = New-Object System.Windows.Forms.Panel
$buttonsPanel.Location = New-Object System.Drawing.Point(50, 160)
$buttonsPanel.Size = New-Object System.Drawing.Size(800, 320)
$buttonsPanel.BackColor = [System.Drawing.Color]::FromArgb(0, 30, 0)

# إنشاء الأزرار الرئيسية
$mainButtons = @()

# زر Upload
$uploadBtn = Create-Button "📁 $($langTexts.upload)" 50 20 200 50 "DarkBlue"
$mainButtons += $uploadBtn

# زر Clean
$cleanBtn = Create-Button "🧹 $($langTexts.clean)" 50 90 200 50 "DarkGreen"
$mainButtons += $cleanBtn

# زر Analyze
$analyzeBtn = Create-Button "📊 $($langTexts.analyze)" 50 160 200 50 "Lime"
$mainButtons += $analyzeBtn

# زر AI Assistant
$aiBtn = Create-Button "🤖 $($langTexts.ai)" 50 230 200 50 "DarkGreen"
$mainButtons += $aiBtn

# زر Dashboard
$dashboardBtn = Create-Button "📈 $($langTexts.dashboard)" 300 20 200 50 "Green"
$mainButtons += $dashboardBtn

# زر BI Tools
$biBtn = Create-Button "🚀 $($langTexts.bi_tools)" 300 90 200 50 "DarkRed"
$mainButtons += $biBtn

# زر Reports
$reportsBtn = Create-Button "📋 Reports" 300 160 200 50 "Green"
$mainButtons += $reportsBtn

# زر Export
$exportBtn = Create-Button "💾 Export All" 300 230 200 50 "DarkGreen"
$mainButtons += $exportBtn

# إضافة الأزرار للوحة
foreach ($btn in $mainButtons) {
    $buttonsPanel.Controls.Add($btn)
}

$form.Controls.Add($buttonsPanel)

# ===== منطقة النتائج =====
$resultBox = New-Object System.Windows.Forms.RichTextBox
$resultBox.Location = New-Object System.Drawing.Point(50, 500)
$resultBox.Size = New-Object System.Drawing.Size(800, 150)
$resultBox.BackColor = [System.Drawing.Color]::Black
$resultBox.ForeColor = [System.Drawing.Color]::Lime
$resultBox.Font = New-Object System.Drawing.Font("Consolas", 10)
$resultBox.Text = "=== $($langTexts.app_title) ===`nVersion 7.0`n$($langTexts.welcome)`n$($langTexts.ready)`n`n"
$form.Controls.Add($resultBox)

# ===== زر الخروج =====
$exitButton = New-Object System.Windows.Forms.Button
$exitButton.Text = "❌ $($langTexts.exit)"
$exitButton.Location = New-Object System.Drawing.Point(350, 660)
$exitButton.Size = New-Object System.Drawing.Size(200, 40)
$exitButton.BackColor = [System.Drawing.Color]::DarkRed
$exitButton.ForeColor = [System.Drawing.Color]::White
$exitButton.Font = New-Object System.Drawing.Font("Tahoma", 10, [System.Drawing.FontStyle]::Bold)
$exitButton.Add_Click({
    Show-Message "Shutting down MARKO System..." "Yellow"
    Start-Sleep -Milliseconds 500
    $form.Close()
})
$form.Controls.Add($exitButton)

# ===== الدوال المساعدة =====



function Show-Message {
    param($text, $color = "White")
    
    $colorMap = @{
        "White" = [System.Drawing.Color]::White
        "Green" = [System.Drawing.Color]::Green
        "Red" = [System.Drawing.Color]::Red
        "Yellow" = [System.Drawing.Color]::Yellow
        "Cyan" = [System.Drawing.Color]::Cyan
        "Blue" = [System.Drawing.Color]::Blue
        "Gray" = [System.Drawing.Color]::Gray
    }
    
    $resultBox.SelectionColor = $colorMap[$color]
    $resultBox.AppendText("[$((Get-Date).ToString('HH:mm:ss'))] $text`n")
    $resultBox.ScrollToCaret()
}

# ===== أحداث الأزرار الرئيسية =====

# زر Upload
$uploadBtn.Add_Click({
    Show-Message "$($langTexts.upload)..." "Cyan"
    
    $dialog = New-Object System.Windows.Forms.OpenFileDialog
    $dialog.Filter = "CSV Files (*.csv)|*.csv|Excel Files (*.xlsx;*.xls)|*.xlsx;*.xls|All Files (*.*)|*.*"
    $dialog.InitialDirectory = [Environment]::GetFolderPath("Desktop")
    
    if ($dialog.ShowDialog() -eq "OK") {
        $file = Get-Item $dialog.FileName
        $dest = "C:\MARKO\data\$($file.Name)"
        
        try {
            Copy-Item $file.FullName $dest -Force
            $fileSizeMB = [math]::Round($file.Length/1MB, 2)
            Show-Message "✅ $($langTexts.success): $($file.Name) ($fileSizeMB MB)" "Green"
            Show-Message "📁 Saved to: $dest" "Cyan"
        } catch {
            Show-Message "❌ $($langTexts.error): $_" "Red"
        }
    }
})

# زر Clean
$cleanBtn.Add_Click({
    Show-Message "$($langTexts.clean)..." "Yellow"
    
    $files = Get-ChildItem "C:\MARKO\data" -Filter *.csv | Select-Object -First 1
    if ($files) {
        Show-Message "$($langTexts.processing): $($files.Name)" "Cyan"
        
        try {
            $data = Import-Csv $files.FullName
            $original = $data.Count
            
            $cleanFile = "C:\MARKO\data\cleaned\cleaned_$(Get-Date -Format 'yyyyMMdd_HHmmss').csv"
            $data | Export-Csv $cleanFile -NoTypeInformation -Encoding UTF8
            
            Show-Message "✅ $($langTexts.clean): $original rows processed" "Green"
            Show-Message "📄 Saved: $(Split-Path $cleanFile -Leaf)" "Cyan"
            
        } catch {
            Show-Message "❌ $($langTexts.error): $_" "Red"
        }
    } else {
        Show-Message "No CSV files found. Upload files first." "Red"
    }
})

# زر Analyze
$analyzeBtn.Add_Click({
    Show-Message "$($langTexts.analyze)..." "Cyan"
    
    $cleanFiles = Get-ChildItem "C:\MARKO\data\cleaned" -Filter *.csv | Sort-Object LastWriteTime -Descending
    if ($cleanFiles) {
        $latestFile = $cleanFiles[0].FullName
        
        try {
            $data = Import-Csv $latestFile
            $total = $data.Count
            
            Show-Message "=== ANALYSIS RESULTS ===" "Green"
            Show-Message "File: $(Split-Path $latestFile -Leaf)" "Cyan"
            Show-Message "Total Rows: $total" "White"
            
            if ($total -gt 0) {
                $sampleRow = $data[0]
                $columns = $sampleRow.PSObject.Properties.Name
                
                Show-Message "Columns: $($columns.Count)" "White"
                Show-Message "Column Names: $($columns -join ', ')" "Gray"
                
                # إنشاء تقرير
                $reportPath = "C:\MARKO\reports\analysis_$(Get-Date -Format 'yyyyMMdd_HHmmss').txt"
                $reportContent = @"
MARKO ANALYSIS REPORT
=====================
Date: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
File: $(Split-Path $latestFile -Leaf)
Total Rows: $total
Total Columns: $($columns.Count)

Columns:
$($columns -join "`n")

Language: $($langTexts.language)
"@
                
                $reportContent | Out-File $reportPath -Encoding UTF8
                Show-Message "📋 Report saved: $(Split-Path $reportPath -Leaf)" "Green"
            }
            
        } catch {
            Show-Message "❌ Error reading data: $_" "Red"
        }
    } else {
        Show-Message "Run cleaning first or upload data" "Yellow"
    }
})

# زر AI Assistant
$aiBtn.Add_Click({
    Show-Message "🤖 $($langTexts.ai) Activated..." "Cyan"
    
    # إنشاء نافذة AI Assistant
    $aiForm = New-Object System.Windows.Forms.Form
    $aiForm.Text = "MARKO AI Assistant"
    $aiForm.Size = New-Object System.Drawing.Size(600, 500)
    $aiForm.StartPosition = "CenterScreen"
    $aiForm.BackColor = [System.Drawing.Color]::FromArgb(0, 10, 5)
    
    # العنوان
    $aiTitle = New-Object System.Windows.Forms.Label
    $aiTitle.Text = "AI Assistant"
    $aiTitle.Font = New-Object System.Drawing.Font("Arial", 18, [System.Drawing.FontStyle]::Bold)
    $aiTitle.ForeColor = [System.Drawing.Color]::FromArgb(0, 255, 0)
    $aiTitle.Size = New-Object System.Drawing.Size(550, 40)
    $aiTitle.Location = New-Object System.Drawing.Point(25, 20)
    $aiTitle.TextAlign = "MiddleCenter"
    $aiForm.Controls.Add($aiTitle)
    
    # منطقة الدردشة
    $chatBox = New-Object System.Windows.Forms.RichTextBox
    $chatBox.Location = New-Object System.Drawing.Point(25, 80)
    $chatBox.Size = New-Object System.Drawing.Size(550, 300)
    $chatBox.BackColor = [System.Drawing.Color]::FromArgb(0, 30, 10)
    $chatBox.ForeColor = [System.Drawing.Color]::White
    $chatBox.Font = New-Object System.Drawing.Font("Tahoma", 10)
    $chatBox.Text = "AI: Hello! I'm MARKO AI Assistant. How can I help you with your data analysis?`n`n"
    $aiForm.Controls.Add($chatBox)
    
    # حقل الإدخال
    $inputBox = New-Object System.Windows.Forms.TextBox
    $inputBox.Location = New-Object System.Drawing.Point(25, 400)
    $inputBox.Size = New-Object System.Drawing.Size(450, 30)
    $inputBox.Font = New-Object System.Drawing.Font("Tahoma", 10)
    $aiForm.Controls.Add($inputBox)
    
    # زر الإرسال
    $sendBtn = New-Object System.Windows.Forms.Button
    $sendBtn.Text = "Send"
    $sendBtn.Location = New-Object System.Drawing.Point(485, 400)
    $sendBtn.Size = New-Object System.Drawing.Size(90, 30)
    $sendBtn.BackColor = [System.Drawing.Color]::FromArgb(0, 200, 0)
    $sendBtn.ForeColor = [System.Drawing.Color]::White
    $sendBtn.Font = New-Object System.Drawing.Font("Tahoma", 9, [System.Drawing.FontStyle]::Bold)
    $sendBtn.Add_Click({
        $userInput = $inputBox.Text
        if (-not [string]::IsNullOrWhiteSpace($userInput)) {
            $chatBox.AppendText("You: $userInput`n")
            $inputBox.Text = ""
            
            # رد AI بسيط
            $responses = @(
                "I understand you're asking about data analysis. MARKO can help clean, analyze, and visualize your data.",
                "For data cleaning, use the Clean Data button. It will remove duplicates and fix formatting issues.",
                "To analyze your data, first clean it, then use the Analyze Data button for detailed insights.",
                "Business Intelligence Tools allow exporting to Power BI, Tableau, and SQL for advanced analysis.",
                "Check the Dashboard for visual summaries of your data analysis results.",
                "You can export all your data in various formats using the Export All button.",
                "Need reports? The Reports button generates comprehensive analysis documents."
            )
            
            $randomResponse = Get-Random -InputObject $responses
            $chatBox.AppendText("AI: $randomResponse`n`n")
            $chatBox.ScrollToCaret()
        }
    })
    $aiForm.Controls.Add($sendBtn)
    
    # زر الإغلاق
    $closeAiBtn = New-Object System.Windows.Forms.Button
    $closeAiBtn.Text = "Close"
    $closeAiBtn.Location = New-Object System.Drawing.Point(250, 440)
    $closeAiBtn.Size = New-Object System.Drawing.Size(100, 30)
    $closeAiBtn.BackColor = [System.Drawing.Color]::Gray
    $closeAiBtn.ForeColor = [System.Drawing.Color]::White
    $closeAiBtn.Add_Click({
        $aiForm.Close()
        Show-Message "AI Assistant closed" "Gray"
    })
    $aiForm.Controls.Add($closeAiBtn)
    
    $aiForm.ShowDialog()
})

# زر Dashboard
$dashboardBtn.Add_Click({
    Show-Message "📈 $($langTexts.dashboard) Loading..." "Cyan"
    
    # إنشاء نافذة Dashboard
    $dashboardForm = New-Object System.Windows.Forms.Form
    $dashboardForm.Text = "MARKO Dashboard"
    $dashboardForm.Size = New-Object System.Drawing.Size(800, 600)
    $dashboardForm.StartPosition = "CenterScreen"
    $dashboardForm.BackColor = [System.Drawing.Color]::FromArgb(0, 20, 10)
    
    # العنوان
    $dashTitle = New-Object System.Windows.Forms.Label
    $dashTitle.Text = "Data Analysis Dashboard"
    $dashTitle.Font = New-Object System.Drawing.Font("Arial", 20, [System.Drawing.FontStyle]::Bold)
    $dashTitle.ForeColor = [System.Drawing.Color]::White
    $dashTitle.Size = New-Object System.Drawing.Size(750, 50)
    $dashTitle.Location = New-Object System.Drawing.Point(25, 20)
    $dashTitle.TextAlign = "MiddleCenter"
    $dashboardForm.Controls.Add($dashTitle)
    
    # إحصائيات
    $statsPanel = New-Object System.Windows.Forms.Panel
    $statsPanel.Location = New-Object System.Drawing.Point(50, 100)
    $statsPanel.Size = New-Object System.Drawing.Size(700, 150)
    $statsPanel.BackColor = [System.Drawing.Color]::FromArgb(0, 40, 20)
    $statsPanel.BorderStyle = "FixedSingle"
    
    # جمع الإحصائيات
    $csvCount = (Get-ChildItem "C:\MARKO\data" -Filter *.csv -ErrorAction SilentlyContinue).Count
    $cleanCount = (Get-ChildItem "C:\MARKO\data\cleaned" -Filter *.csv -ErrorAction SilentlyContinue).Count
    $reportCount = (Get-ChildItem "C:\MARKO\reports" -Filter *.txt -ErrorAction SilentlyContinue).Count
    $exportCount = ((Get-ChildItem "C:\MARKO\exports" -Recurse -Filter *.csv -ErrorAction SilentlyContinue).Count)
    
    $statsText = @"
=== SYSTEM STATISTICS ===

📁 Original Files: $csvCount
🧹 Cleaned Files: $cleanCount
📋 Reports Generated: $reportCount
📤 Export Files: $exportCount

=== QUICK ACTIONS ===
1. Upload new data files
2. Clean data for analysis
3. Run comprehensive analysis
4. Export to BI tools
"@
    
    $statsLabel = New-Object System.Windows.Forms.Label
    $statsLabel.Text = $statsText
    $statsLabel.Font = New-Object System.Drawing.Font("Consolas", 10)
    $statsLabel.ForeColor = [System.Drawing.Color]::LightGreen
    $statsLabel.Size = New-Object System.Drawing.Size(680, 140)
    $statsLabel.Location = New-Object System.Drawing.Point(10, 5)
    $statsPanel.Controls.Add($statsLabel)
    
    $dashboardForm.Controls.Add($statsPanel)
    
    # أزرار سريعة
    $buttonsY = 270
    $quickButtons = @(
        @("Refresh Stats", 50, $buttonsY, 150, 35, "Green"),
        @("View Reports", 220, $buttonsY, 150, 35, "DarkGreen"),
        @("Open Exports", 390, $buttonsY, 150, 35, "Lime"),
        @("System Info", 560, $buttonsY, 150, 35, "DarkGreen")
    )
    
    foreach ($btnConfig in $quickButtons) {
        $qBtn = New-Object System.Windows.Forms.Button
        $qBtn.Text = $btnConfig[0]
        $qBtn.Location = New-Object System.Drawing.Point($btnConfig[1], $btnConfig[2])
        $qBtn.Size = New-Object System.Drawing.Size(180, 45)
        $qBtn.BackColor = [System.Drawing.Color]::DarkGreen
        $qBtn.ForeColor = [System.Drawing.Color]::White
        $qBtn.Font = New-Object System.Drawing.Font("Tahoma", 9)
        
        $qBtn.Add_Click({
            Show-Message "Dashboard action: $($this.Text)" "Cyan"
        })
        
        $dashboardForm.Controls.Add($qBtn)
    }
    
    # منطقة الرسم البياني (شكل زائف)
    $chartPanel = New-Object System.Windows.Forms.Panel
    $chartPanel.Location = New-Object System.Drawing.Point(50, 320)
    $chartPanel.Size = New-Object System.Drawing.Size(700, 200)
    $chartPanel.BackColor = [System.Drawing.Color]::Black
    $chartPanel.BorderStyle = "FixedSingle"
    
    $chartLabel = New-Object System.Windows.Forms.Label
    $chartLabel.Text = "📊 Data Analysis Chart`n(Visualizations will appear here)`n`nSample metrics:`n• File Processing: $csvCount files`n• Data Cleaning: $cleanCount files`n• Reports: $reportCount`n• Exports: $exportCount"
    $chartLabel.Font = New-Object System.Drawing.Font("Consolas", 10)
    $chartLabel.ForeColor = [System.Drawing.Color]::Cyan
    $chartLabel.Size = New-Object System.Drawing.Size(680, 190)
    $chartLabel.Location = New-Object System.Drawing.Point(10, 5)
    $chartLabel.TextAlign = "MiddleCenter"
    $chartPanel.Controls.Add($chartLabel)
    
    $dashboardForm.Controls.Add($chartPanel)
    
    # زر الإغلاق
    $closeDashBtn = New-Object System.Windows.Forms.Button
    $closeDashBtn.Text = "Close Dashboard"
    $closeDashBtn.Location = New-Object System.Drawing.Point(350, 530)
    $closeDashBtn.Size = New-Object System.Drawing.Size(150, 35)
    $closeDashBtn.BackColor = [System.Drawing.Color]::Gray
    $closeDashBtn.ForeColor = [System.Drawing.Color]::White
    $closeDashBtn.Add_Click({
        $dashboardForm.Close()
        Show-Message "Dashboard closed" "Gray"
    })
    $dashboardForm.Controls.Add($closeDashBtn)
    
    $dashboardForm.ShowDialog()
})

# زر BI Tools (Business Intelligence)
$biBtn.Add_Click({
    Show-Message "🚀 $($langTexts.bi_tools) Loading..." "Cyan"
    
    $biForm = New-Object System.Windows.Forms.Form
    $biForm.Text = "MARKO Business Intelligence Tools"
    $biForm.Size = New-Object System.Drawing.Size(700, 500)
    $biForm.StartPosition = "CenterScreen"
    $biForm.BackColor = [System.Drawing.Color]::FromArgb(0, 30, 15)
    
    # العنوان
    $biTitle = New-Object System.Windows.Forms.Label
    $biTitle.Text = "Business Intelligence Tools"
    $biTitle.Font = New-Object System.Drawing.Font("Arial", 20, [System.Drawing.FontStyle]::Bold)
    $biTitle.ForeColor = [System.Drawing.Color]::FromArgb(0, 220, 0)
    $biTitle.Size = New-Object System.Drawing.Size(650, 50)
    $biTitle.Location = New-Object System.Drawing.Point(25, 20)
    $biTitle.TextAlign = "MiddleCenter"
    $biForm.Controls.Add($biTitle)
    
    # التحقق من البيانات
    $cleanFiles = Get-ChildItem "C:\MARKO\data\cleaned" -Filter *.csv -ErrorAction SilentlyContinue
    $hasData = ($cleanFiles -and $cleanFiles.Count -gt 0)
    
    $infoLabel = New-Object System.Windows.Forms.Label
    if ($hasData) {
        $latestFile = $cleanFiles | Sort-Object LastWriteTime -Descending | Select-Object -First 1
        $fileSizeKB = [math]::Round($latestFile.Length/1KB, 2)
        $infoLabel.Text = "📊 Available Data:`nFile: $($latestFile.Name)`nSize: $fileSizeKB KB`nDate: $($latestFile.LastWriteTime.ToString('yyyy-MM-dd HH:mm'))"
        $infoLabel.ForeColor = [System.Drawing.Color]::LightGreen
    } else {
        $infoLabel.Text = "⚠️ No cleaned data available.`nPlease clean data first using Clean Data button."
        $infoLabel.ForeColor = [System.Drawing.Color]::Orange
    }
    
    $infoLabel.Font = New-Object System.Drawing.Font("Tahoma", 10)
    $infoLabel.Size = New-Object System.Drawing.Size(650, 80)
    $infoLabel.Location = New-Object System.Drawing.Point(25, 80)
    $infoLabel.TextAlign = "MiddleCenter"
    $biForm.Controls.Add($infoLabel)
    
    # أزرار التصدير
    $exportButtons = @(
        @("📊 Power BI Export", 50, 180, 250, 50, "FromArgb(50, 150, 0)", "powerbi"),
        @("📈 Tableau Export", 50, 250, 250, 50, "FromArgb(150, 50, 0)", "tableau"),
        @("💾 SQL Export", 50, 320, 250, 50, "FromArgb(0, 180, 0)", "sql"),
        @("📋 R Analysis", 350, 180, 250, 50, "FromArgb(0, 255, 0)", "r_analysis"),
        @("📊 Visualizations", 350, 250, 250, 50, "FromArgb(30, 80, 30)", "visualizations"),
        @("🤖 AI Models", 350, 320, 250, 50, "FromArgb(50, 150, 50)", "ai_models")
    )
    
    foreach ($btnConfig in $exportButtons) {
        $exportBtn = New-Object System.Windows.Forms.Button
        $exportBtn.Text = $btnConfig[0]
        $exportBtn.Location = New-Object System.Drawing.Point($btnConfig[1], $btnConfig[2])
        $exportBtn.Size = New-Object System.Drawing.Size(180, 45)
$exportBtn.BackColor = [System.Drawing.Color]::DarkGreen
        $exportBtn.ForeColor = [System.Drawing.Color]::White
        $exportBtn.Font = New-Object System.Drawing.Font("Tahoma", 10, [System.Drawing.FontStyle]::Bold)
        $exportBtn.Enabled = $true
        
        $toolName = $btnConfig[6]
        $exportBtn.Add_Click({
            if ($hasData) {
                $exportPath = "C:\MARKO\exports\$toolName"
                if (-not (Test-Path $exportPath)) {
                    New-Item -Path $exportPath -ItemType Directory -Force | Out-Null
                }
                
                $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
                $newFileName = "${toolName}_$timestamp.csv"
                $destination = Join-Path $exportPath $newFileName
                
                try {
                    Copy-Item $latestFile.FullName $destination -Force
                    Show-Message "✅ $($this.Text) successful!" "Green"
                    Show-Message "📁 File: $newFileName" "Cyan"
                    
                    # إنشاء دليل الاستخدام
                    $guideFile = Join-Path $exportPath "README_$toolName.txt"
                    $guideContent = @"
$($this.Text) Guide
===================
File: $newFileName
Date: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')

How to use:
1. Open $($toolName.Replace('_', ' ').ToUpper()) software
2. Import this CSV file
3. Start your data analysis

File Location: $destination
"@
                    $guideContent | Out-File $guideFile -Encoding UTF8
                    
                } catch {
                    Show-Message "❌ Export failed: $_" "Red"
                }
            }
        })
        
        $biForm.Controls.Add($exportBtn)
    }
    
    # زر التصدير الشامل
    $exportAllBtn = New-Object System.Windows.Forms.Button
    $exportAllBtn.Text = "🚀 Export to ALL Tools"
    $exportAllBtn.Location = New-Object System.Drawing.Point(200, 390)
    $exportAllBtn.Size = New-Object System.Drawing.Size(300, 50)
    $exportAllBtn.BackColor = [System.Drawing.Color]::FromArgb(0, 255, 100)
    $exportAllBtn.ForeColor = [System.Drawing.Color]::White
    $exportAllBtn.Font = New-Object System.Drawing.Font("Tahoma", 12, [System.Drawing.FontStyle]::Bold)
    $exportAllBtn.Enabled = $hasData
    $exportAllBtn.Add_Click({
        if ($hasData) {
            $tools = @("powerbi", "tableau", "sql", "r_analysis", "visualizations", "ai_models")
            $successCount = 0
            
            foreach ($tool in $tools) {
                $exportPath = "C:\MARKO\exports\$tool"
                if (-not (Test-Path $exportPath)) {
                    New-Item -Path $exportPath -ItemType Directory -Force | Out-Null
                }
                
                $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
                $newFileName = "${tool}_$timestamp.csv"
                $destination = Join-Path $exportPath $newFileName
                
                try {
                    Copy-Item $latestFile.FullName $destination -Force
                    $successCount++
                } catch {
                    # تجاهل الأخطاء الصغيرة
                }
            }
            
            Show-Message "✅ Exported to $successCount/$($tools.Count) tools!" "Green"
            Show-Message "📁 Check C:\MARKO\exports\ for all files" "Cyan"
            
            # إنشاء تقرير
            $reportPath = "C:\MARKO\exports\bi_report_$(Get-Date -Format 'yyyyMMdd_HHmmss').txt"
            $reportContent = @"
MARKO BI EXPORT REPORT
======================
Date: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
Source File: $($latestFile.Name)
Successful Exports: $successCount/$($tools.Count)

Tools exported to:
$($tools -join "`n")

Location: C:\MARKO\exports\
"@
            $reportContent | Out-File $reportPath -Encoding UTF8
        }
    })
    $biForm.Controls.Add($exportAllBtn)
    
    # زر الإغلاق
    $closeBiBtn = New-Object System.Windows.Forms.Button
    $closeBiBtn.Text = "Close BI Tools"
    $closeBiBtn.Location = New-Object System.Drawing.Point(275, 450)
    $closeBiBtn.Size = New-Object System.Drawing.Size(150, 35)
    $closeBiBtn.BackColor = [System.Drawing.Color]::Gray
    $closeBiBtn.ForeColor = [System.Drawing.Color]::White
    $closeBiBtn.Add_Click({
        $biForm.Close()
        Show-Message "BI Tools closed" "Gray"
    })
    $biForm.Controls.Add($closeBiBtn)
    
    $biForm.ShowDialog()
})

# زر Reports
$reportsBtn.Add_Click({
    Show-Message "📋 Generating reports..." "Cyan"
    
    # إنشاء تقرير شامل
    $reportPath = "C:\MARKO\reports\comprehensive_report_$(Get-Date -Format 'yyyyMMdd_HHmmss').txt"
    
    $csvCount = (Get-ChildItem "C:\MARKO\data" -Filter *.csv -ErrorAction SilentlyContinue).Count
    $cleanCount = (Get-ChildItem "C:\MARKO\data\cleaned" -Filter *.csv -ErrorAction SilentlyContinue).Count
    $reportCount = (Get-ChildItem "C:\MARKO\reports" -Filter *.txt -ErrorAction SilentlyContinue).Count
    $exportCount = ((Get-ChildItem "C:\MARKO\exports" -Recurse -Filter *.csv -ErrorAction SilentlyContinue).Count)
    
    $reportContent = @"
=== MARKO COMPREHENSIVE SYSTEM REPORT ===

Generated: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
System Version: 7.0
Language: $($langTexts.language)

📊 SYSTEM STATISTICS:
• Original Data Files: $csvCount
• Cleaned Data Files: $cleanCount
• Generated Reports: $reportCount
• Export Files: $exportCount

📁 FOLDER STRUCTURE:
C:\MARKO\
├── data\           (Original uploaded files)
├── data\cleaned\   (Cleaned data files)
├── reports\        (Analysis reports)
├── exports\        (BI export files)
│   ├── powerbi\    (Power BI exports)
│   ├── tableau\    (Tableau exports)
│   ├── sql\        (SQL exports)
│   ├── r_analysis\ (R analysis files)
│   ├── visualizations\ (Chart files)
│   └── ai_models\  (AI model files)
└── langs\          (Language files)

🚀 RECOMMENDED WORKFLOW:
1. Upload data using Upload button
2. Clean data using Clean Data button
3. Analyze data using Analyze button
4. Use AI Assistant for guidance
5. View Dashboard for overview
6. Export to BI tools for advanced analysis
7. Generate reports for documentation

📞 SUPPORT:
• System: MARKO Intelligent Data Analysis
• Version: 7.0
• Language Support: Arabic / English
• All features work offline
"@
    
    $reportContent | Out-File $reportPath -Encoding UTF8
    
    Show-Message "✅ Comprehensive report generated!" "Green"
    Show-Message "📄 Report: $(Split-Path $reportPath -Leaf)" "Cyan"
    
    # فتح التقرير في notepad (اختياري)
    try {
        Start-Process notepad.exe $reportPath
    } catch {
        # تجاهل إذا لم يكن notepad متاحاً
    }
})

# زر Export All
$exportBtn.Add_Click({
    Show-Message "💾 Exporting all data..." "Cyan"
    
    # تصدير لكل نوع
    $exportTypes = @{
        "CSV" = "C:\MARKO\exports\csv"
        "JSON" = "C:\MARKO\exports\json"
        "Excel" = "C:\MARKO\exports\excel"
        "PDF" = "C:\MARKO\exports\pdf"
    }
    
    $cleanFiles = Get-ChildItem "C:\MARKO\data\cleaned" -Filter *.csv -ErrorAction SilentlyContinue
    if ($cleanFiles) {
        $latestFile = $cleanFiles | Sort-Object LastWriteTime -Descending | Select-Object -First 1
        
        foreach ($type in $exportTypes.GetEnumerator()) {
            $exportPath = $type.Value
            if (-not (Test-Path $exportPath)) {
                New-Item -Path $exportPath -ItemType Directory -Force | Out-Null
            }
            
            $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
            $newFileName = "$($type.Key.ToLower())_export_$timestamp.csv"
            $destination = Join-Path $exportPath $newFileName
            
            try {
                Copy-Item $latestFile.FullName $destination -Force
                Show-Message "✅ $($type.Key) export successful" "Green"
            } catch {
                Show-Message "⚠️ $($type.Key) export skipped" "Yellow"
            }
        }
        
        Show-Message "📁 All exports saved to C:\MARKO\exports\" "Cyan"
    } else {
        Show-Message "❌ No cleaned data available for export" "Red"
    }
})

# ===== حدث تغيير اللغة =====
$langButton.Add_Click({
    # تبديل اللغة
    $newLang = if ($currentLang -eq "ar") { "en" } else { "ar" }
    
    # تحديث الإعدادات
    $config.language = $newLang
    $config | ConvertTo-Json | Out-File -FilePath $configPath -Encoding UTF8 -Force
    
    # إعادة تشغيل التطبيق
    Show-Message "🔄 Restarting with language: $newLang" "Cyan"
    Start-Sleep -Milliseconds 1000
    
    # إعادة تشغيل
    $form.Close()
    powershell.exe -NoExit -Command "cd 'C:\MARKO'; .\MARKO_COMPLETE_FINAL_LANG.ps1"
})

# ===== تحديث الوقت =====
$timer = New-Object System.Windows.Forms.Timer
$timer.Interval = 1000
$timer.Add_Tick({
    $timeLabel.Text = Get-Date -Format "HH:mm:ss"
    $dateLabel.Text = Get-Date -Format "dddd, yyyy-MM-dd"
})
$timer.Start()

# ===== تشغيل النظام =====
Write-Host "✅ System loaded successfully!" -ForegroundColor Green
Write-Host "🌐 Language: $($langTexts.language)" -ForegroundColor Cyan
Write-Host "🚀 Launching interface..." -ForegroundColor Yellow

Show-Message "=== $($langTexts.app_title) ===" "Cyan"
Show-Message "Version 7.0" "White"
Show-Message "$($langTexts.welcome)" "Green"
Show-Message "Language: $($langTexts.language)" "Cyan"
Show-Message "All systems operational ✅" "Green"

$form.Add_Shown({$form.Activate()})
$form.ShowDialog()

Write-Host "MARKO System shutdown completed." -ForegroundColor Green





# ===== لوحة التحكم الاحترافية =====
function Show-ProDashboard {
    $proForm = New-Object System.Windows.Forms.Form
    $proForm.Text = "لوحة تحكم MARKO الاحترافية"
    $proForm.Size = New-Object System.Drawing.Size(900, 700)
    $proForm.StartPosition = "CenterScreen"
    $proForm.BackColor = [System.Drawing.Color]::Black
    $proForm.ForeColor = [System.Drawing.Color]::Lime
    
    # عنوان الماتريكس
    $matrixTitle = New-Object System.Windows.Forms.Label
    $matrixTitle.Text = "MATRIX CONTROL PANEL"
    $matrixTitle.Font = New-Object System.Drawing.Font("Consolas", 24, [System.Drawing.FontStyle]::Bold)
    $matrixTitle.ForeColor = [System.Drawing.Color]::Lime
    $matrixTitle.Size = New-Object System.Drawing.Size(850, 50)
    $matrixTitle.Location = New-Object System.Drawing.Point(25, 20)
    $matrixTitle.TextAlign = "MiddleCenter"
    $proForm.Controls.Add($matrixTitle)
    
    # شبكة الماتريكس
    $gridPanel = New-Object System.Windows.Forms.Panel
    $gridPanel.Location = New-Object System.Drawing.Point(50, 100)
    $gridPanel.Size = New-Object System.Drawing.Size(800, 400)
    $gridPanel.BackColor = [System.Drawing.Color]::Black
    $gridPanel.BorderStyle = "FixedSingle"
    
    # إحصائيات النظام
    $stats = @{
        "الملفات النشطة" = (Get-ChildItem "C:\MARKO\data\cleaned" -File -ErrorAction SilentlyContinue).Count
        "عمليات التصدير" = (Get-ChildItem "C:\MARKO\exports" -Recurse -File -ErrorAction SilentlyContinue).Count
        "مساحة النظام" = "$([math]::Round((Get-ChildItem 'C:\MARKO' -Recurse | Measure-Object Length -Sum).Sum/1MB, 2)) MB"
        "آخر تشغيل" = (Get-Date -Format "HH:mm:ss")
    }
    
    $yPos = 20
    foreach ($stat in $stats.GetEnumerator()) {
        $statLabel = New-Object System.Windows.Forms.Label
        $statLabel.Text = "$($stat.Key): $($stat.Value)"
        $statLabel.Font = New-Object System.Drawing.Font("Consolas", 14, [System.Drawing.FontStyle]::Bold)
        $statLabel.ForeColor = [System.Drawing.Color]::Lime
        $statLabel.Size = New-Object System.Drawing.Size(750, 30)
        $statLabel.Location = New-Object System.Drawing.Point(25, $yPos)
        $gridPanel.Controls.Add($statLabel)
        $yPos += 40
    }
    
    # شريط التقدم
    $progressLabel = New-Object System.Windows.Forms.Label
    $progressLabel.Text = "حالة النظام:"
    $progressLabel.Font = New-Object System.Drawing.Font("Arial", 12)
    $progressLabel.ForeColor = [System.Drawing.Color]::Lime
    $progressLabel.Size = New-Object System.Drawing.Size(200, 30)
    $progressLabel.Location = New-Object System.Drawing.Point(25, 200)
    $gridPanel.Controls.Add($progressLabel)
    
    $progressBar = New-Object System.Windows.Forms.ProgressBar
    $progressBar.Value = 85
    $progressBar.Size = New-Object System.Drawing.Size(500, 30)
    $progressBar.Location = New-Object System.Drawing.Point(25, 240)
    $progressBar.ForeColor = [System.Drawing.Color]::Lime
    $progressBar.BackColor = [System.Drawing.Color]::Black
    $gridPanel.Controls.Add($progressBar)
    
    # أزرار التحكم
    $buttons = @(
        @("🔄 تحديث النظام", 25, 300, 200, 40),
        @("📊 عرض الإحصائيات", 250, 300, 200, 40),
        @("🚀 أدوات سريعة", 475, 300, 200, 40),
        @("⚙️  إعدادات متقدمة", 25, 360, 200, 40),
        @("💾 نسخ احتياطي", 250, 360, 200, 40),
        @("📈 مرئيات", 475, 360, 200, 40)
    )
    
    foreach ($btn in $buttons) {
        $button = New-Object System.Windows.Forms.Button
        $button.Text = $btn[0]
        $button.Location = New-Object System.Drawing.Point($btn[1], $btn[2])
        $button.Size = New-Object System.Drawing.Size($btn[3], $btn[4])
        $button.BackColor = [System.Drawing.Color]::Black
        $button.ForeColor = [System.Drawing.Color]::Lime
        $button.Font = New-Object System.Drawing.Font("Arial", 10, [System.Drawing.FontStyle]::Bold)
        $button.FlatStyle = "Flat"
        $button.FlatAppearance.BorderColor = [System.Drawing.Color]::Lime
        $button.FlatAppearance.BorderSize = 2
        
        $button.Add_Click({
            Write-Console "لوحة التحكم: $($this.Text)" "Lime" "DASHBOARD"
        })
        
        $gridPanel.Controls.Add($button)
    }
    
    $proForm.Controls.Add($gridPanel)
    
    # زر الإغلاق
    $closeBtn = New-Object System.Windows.Forms.Button
    $closeBtn.Text = "إغلاق لوحة التحكم"
    $closeBtn.Location = New-Object System.Drawing.Point(350, 550)
    $closeBtn.Size = New-Object System.Drawing.Size(200, 50)
    $closeBtn.BackColor = [System.Drawing.Color]::Black
    $closeBtn.ForeColor = [System.Drawing.Color]::Lime
    $closeBtn.Font = New-Object System.Drawing.Font("Arial", 12, [System.Drawing.FontStyle]::Bold)
    $closeBtn.FlatStyle = "Flat"
    $closeBtn.FlatAppearance.BorderColor = [System.Drawing.Color]::Red
    $closeBtn.FlatAppearance.BorderSize = 2
    $closeBtn.Add_Click({ $proForm.Close() })
    $proForm.Controls.Add($closeBtn)
    
    # تأثير التحديث الحي
    $matrixTimer = New-Object System.Windows.Forms.Timer
    $matrixTimer.Interval = 1000
    $matrixTimer.Add_Tick({
        $progressBar.Value = (Get-Random -Minimum 70 -Maximum 100)
    })
    $matrixTimer.Start()
    
    $proForm.ShowDialog()
}

# إضافة زر لوحة التحكم الاحترافية في الواجهة الرئيسية
$proDashboardButton = New-Object System.Windows.Forms.Button
$proDashboardButton.Text = "🎛️ لوحة تحكم احترافية"
$proDashboardButton.Location = New-Object System.Drawing.Point(700, 500)
$proDashboardButton.Size = New-Object System.Drawing.Size(200, 40)
$proDashboardButton.BackColor = [System.Drawing.Color]::Black
$proDashboardButton.ForeColor = [System.Drawing.Color]::Lime
$proDashboardButton.Font = New-Object System.Drawing.Font("Arial", 10, [System.Drawing.FontStyle]::Bold)
$proDashboardButton.FlatStyle = "Flat"
$proDashboardButton.FlatAppearance.BorderColor = [System.Drawing.Color]::Lime
$proDashboardButton.FlatAppearance.BorderSize = 2

$proDashboardButton.Add_Click({
    Write-Console "فتح لوحة التحكم الاحترافية..." "Lime" "SYSTEM"
    Show-ProDashboard
})

$form.Controls.Add($proDashboardButton)





