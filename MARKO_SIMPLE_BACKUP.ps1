# MARKO_EMERGENCY_FIX.ps1
# إصلاح طارئ في حالة فشل التطبيق الرئيسي

Write-Host "=== تشغيل إصدار مبسط من MARKO ===" -ForegroundColor Green

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$form = New-Object System.Windows.Forms.Form
$form.Text = "MARKO - Simple Version"
$form.Size = New-Object System.Drawing.Size(800, 600)
$form.BackColor = [System.Drawing.Color]::Black
$form.ForeColor = [System.Drawing.Color]::Lime

# زر رفع الملف
$uploadBtn = New-Object System.Windows.Forms.Button
$uploadBtn.Text = "📁 رفع ملف"
$uploadBtn.Location = New-Object System.Drawing.Point(50, 50)
$uploadBtn.Size = New-Object System.Drawing.Size(200, 50)
$uploadBtn.BackColor = [System.Drawing.Color]::DarkGreen
$uploadBtn.ForeColor = [System.Drawing.Color]::White
$form.Controls.Add($uploadBtn)

$uploadBtn.Add_Click({
    [System.Windows.Forms.MessageBox]::Show("رفع ملف", "MARKO")
})

# زر التحليل
$analyzeBtn = New-Object System.Windows.Forms.Button
$analyzeBtn.Text = "📊 تحليل البيانات"
$analyzeBtn.Location = New-Object System.Drawing.Point(50, 120)
$analyzeBtn.Size = New-Object System.Drawing.Size(200, 50)
$analyzeBtn.BackColor = [System.Drawing.Color]::Green
$analyzeBtn.ForeColor = [System.Drawing.Color]::White
$form.Controls.Add($analyzeBtn)

$form.ShowDialog()
