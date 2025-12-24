# MARKO_CLEAN.ps1
# نسخة نظيفة من التطبيق

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

# النافذة الرئيسية
$form = New-Object System.Windows.Forms.Form
$form.Text = "MARKO - نظام تحليل البيانات"
$form.Size = New-Object System.Drawing.Size(900, 650)
$form.StartPosition = "CenterScreen"
$form.BackColor = [System.Drawing.Color]::Black
$form.ForeColor = [System.Drawing.Color]::Lime

# العنوان
$title = New-Object System.Windows.Forms.Label
$title.Text = "MARKO MATRIX SYSTEM"
$title.Font = New-Object System.Drawing.Font("Consolas", 24, [System.Drawing.FontStyle]::Bold)
$title.ForeColor = [System.Drawing.Color]::Lime
$title.Size = New-Object System.Drawing.Size(800, 50)
$title.Location = New-Object System.Drawing.Point(50, 20)
$title.TextAlign = "MiddleCenter"
$form.Controls.Add($title)

# زر رفع الملف
$uploadBtn = New-Object System.Windows.Forms.Button
$uploadBtn.Text = "📁 رفع ملف"
$uploadBtn.Location = New-Object System.Drawing.Point(50, 100)
$uploadBtn.Size = New-Object System.Drawing.Size(200, 50)
$uploadBtn.BackColor = [System.Drawing.Color]::DarkGreen
$uploadBtn.ForeColor = [System.Drawing.Color]::White
$uploadBtn.Font = New-Object System.Drawing.Font("Arial", 11, [System.Drawing.FontStyle]::Bold)
$uploadBtn.FlatStyle = "Flat"
$uploadBtn.Add_Click({ [System.Windows.Forms.MessageBox]::Show("رفع ملف") })
$form.Controls.Add($uploadBtn)

# زر التحليل
$analyzeBtn = New-Object System.Windows.Forms.Button
$analyzeBtn.Text = "📊 تحليل البيانات"
$analyzeBtn.Location = New-Object System.Drawing.Point(50, 170)
$analyzeBtn.Size = New-Object System.Drawing.Size(200, 50)
$analyzeBtn.BackColor = [System.Drawing.Color]::Green
$analyzeBtn.ForeColor = [System.Drawing.Color]::White
$analyzeBtn.Font = New-Object System.Drawing.Font("Arial", 11, [System.Drawing.FontStyle]::Bold)
$analyzeBtn.FlatStyle = "Flat"
$analyzeBtn.Add_Click({ [System.Windows.Forms.MessageBox]::Show("تحليل البيانات") })
$form.Controls.Add($analyzeBtn)

# زر الخروج
$exitBtn = New-Object System.Windows.Forms.Button
$exitBtn.Text = "خروج"
$exitBtn.Location = New-Object System.Drawing.Point(50, 400)
$exitBtn.Size = New-Object System.Drawing.Size(200, 50)
$exitBtn.BackColor = [System.Drawing.Color]::DarkRed
$exitBtn.ForeColor = [System.Drawing.Color]::White
$exitBtn.Font = New-Object System.Drawing.Font("Arial", 11, [System.Drawing.FontStyle]::Bold)
$exitBtn.Add_Click({ $form.Close() })
$form.Controls.Add($exitBtn)

$form.ShowDialog()
