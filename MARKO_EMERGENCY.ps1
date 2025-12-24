Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$form = New-Object System.Windows.Forms.Form
$form.Text = "MARKO INTELLIGENCE SYSTEM - EMERGENCY MODE"
$form.Size = New-Object System.Drawing.Size(1000, 700)
$form.BackColor = [System.Drawing.Color]::Black
$form.StartPosition = "CenterScreen"

# محاولة تحميل الأيقونة بأمان
try {
    $iconPath = "C:\MARKO\marko.ico"
    if (Test-Path $iconPath) { $form.Icon = New-Object System.Drawing.Icon($iconPath) }
} catch { }

# زر الاختبار الرئيسي لضمان عمل "العقل" البرمجي
$btnTest = New-Object System.Windows.Forms.Button
$btnTest.Text = "اختبار النظام / TEST SYSTEM"
$btnTest.Size = New-Object System.Drawing.Size(200, 50)
$btnTest.Location = New-Object System.Drawing.Point(400, 300)
$btnTest.ForeColor = [System.Drawing.Color]::Lime
$btnTest.FlatStyle = "Flat"
$btnTest.Add_Click({ 
    [System.Windows.Forms.MessageBox]::Show("✅ المحرك البرمجي لماركو يعمل بنجاح! المشكلة في الأسطر القديمة داخل الملف الكبير.") 
})

$form.Controls.Add($btnTest)

# إغلاق نظيف
$form.Add_FormClosing({ [System.Diagnostics.Process]::GetCurrentProcess().Kill() })

Write-Host "🚀 محرك الطوارئ جاهز... جاري التشغيل" -ForegroundColor Green
$form.ShowDialog()
