# MARKO_BI_STANDALONE.ps1 - واجهة مستقلة لأدوات BI
# ================================================

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

# إنشاء النموذج الرئيسي
$form = New-Object System.Windows.Forms.Form
$form.Text = "MARKO Business Intelligence Tools"
$form.Size = New-Object System.Drawing.Size(900, 600)
$form.StartPosition = "CenterScreen"
$form.BackColor = [System.Drawing.Color]::FromArgb(240, 240, 240)

# دالة لعرض الرسائل
function Show-BIMessage {
    param($message, $color = "Black")
    
    $colorMap = @{
        "Green" = [System.Drawing.Color]::Green
        "Red" = [System.Drawing.Color]::Red
        "Blue" = [System.Drawing.Color]::Blue
        "Cyan" = [System.Drawing.Color]::DarkCyan
        "Yellow" = [System.Drawing.Color]::DarkOrange
        "Gray" = [System.Drawing.Color]::Gray
    }
    
    $messageBox = New-Object System.Windows.Forms.RichTextBox
    $messageBox.Location = New-Object System.Drawing.Point(20, 450)
    $messageBox.Size = New-Object System.Drawing.Size(840, 100)
    $messageBox.BackColor = [System.Drawing.Color]::White
    $messageBox.BorderStyle = "FixedSingle"
    $messageBox.ReadOnly = $true
    
    $messageBox.SelectionColor = $colorMap[$color]
    $messageBox.AppendText("$message`n")
    
    $form.Controls.Add($messageBox)
    
    # إزالة الرسالة بعد 5 ثواني
    Start-Sleep -Seconds 5
    $form.Controls.Remove($messageBox)
}

# العنوان
$titleLabel = New-Object System.Windows.Forms.Label
$titleLabel.Text = "🎯 MARKO Business Intelligence Tools"
$titleLabel.Font = New-Object System.Drawing.Font("Segoe UI", 16, [System.Drawing.FontStyle]::Bold)
$titleLabel.ForeColor = [System.Drawing.Color]::FromArgb(0, 120, 215)
$titleLabel.Size = New-Object System.Drawing.Size(800, 40)
$titleLabel.Location = New-Object System.Drawing.Point(50, 20)
$titleLabel.TextAlign = "MiddleCenter"
$form.Controls.Add($titleLabel)

# زر التحليل الرئيسي
$mainBIButton = New-Object System.Windows.Forms.Button
$mainBIButton.Text = "🔍 تحليل البيانات باستخدام BI"
$mainBIButton.Font = New-Object System.Drawing.Font("Segoe UI", 12, [System.Drawing.FontStyle]::Bold)
$mainBIButton.BackColor = [System.Drawing.Color]::FromArgb(0, 120, 215)
$mainBIButton.ForeColor = [System.Drawing.Color]::White
$mainBIButton.Size = New-Object System.Drawing.Size(300, 60)
$mainBIButton.Location = New-Object System.Drawing.Point(300, 100)
$mainBIButton.FlatStyle = "Flat"
$mainBIButton.FlatAppearance.BorderSize = 0

$mainBIButton.Add_Click({
    Show-BIMessage "جاري تشغيل أدوات Business Intelligence..." "Cyan"
    
    # كود التحليل هنا (نفس كود الزر السابق)
    # ... يمكن نسخ الكود من الزر السابق ...
})

$form.Controls.Add($mainBIButton)

# زر Power BI
$powerBIButton = New-Object System.Windows.Forms.Button
$powerBIButton.Text = "📊 تصدير إلى Power BI"
$powerBIButton.Font = New-Object System.Drawing.Font("Segoe UI", 10)
$powerBIButton.BackColor = [System.Drawing.Color]::FromArgb(242, 101, 34)
$powerBIButton.ForeColor = [System.Drawing.Color]::White
$powerBIButton.Size = New-Object System.Drawing.Size(200, 40)
$powerBIButton.Location = New-Object System.Drawing.Point(100, 200)
$form.Controls.Add($powerBIButton)

# زر Tableau
$tableauButton = New-Object System.Windows.Forms.Button
$tableauButton.Text = "📈 تصدير إلى Tableau"
$tableauButton.Font = New-Object System.Drawing.Font("Segoe UI", 10)
$tableauButton.BackColor = [System.Drawing.Color]::FromArgb(224, 62, 54)
$tableauButton.ForeColor = [System.Drawing.Color]::White
$tableauButton.Size = New-Object System.Drawing.Size(200, 40)
$tableauButton.Location = New-Object System.Drawing.Point(350, 200)
$form.Controls.Add($tableauButton)

# زر SQL
$sqlButton = New-Object System.Windows.Forms.Button
$sqlButton.Text = "💾 حفظ في SQL Database"
$sqlButton.Font = New-Object System.Drawing.Font("Segoe UI", 10)
$sqlButton.BackColor = [System.Drawing.Color]::FromArgb(0, 164, 239)
$sqlButton.ForeColor = [System.Drawing.Color]::White
$sqlButton.Size = New-Object System.Drawing.Size(200, 40)
$sqlButton.Location = New-Object System.Drawing.Point(600, 200)
$form.Controls.Add($sqlButton)

# زر التقارير
$reportsButton = New-Object System.Windows.Forms.Button
$reportsButton.Text = "📋 إنشاء التقارير"
$reportsButton.Font = New-Object System.Drawing.Font("Segoe UI", 10)
$reportsButton.BackColor = [System.Drawing.Color]::FromArgb(124, 179, 66)
$reportsButton.ForeColor = [System.Drawing.Color]::White
$reportsButton.Size = New-Object System.Drawing.Size(200, 40)
$reportsButton.Location = New-Object System.Drawing.Point(100, 280)
$form.Controls.Add($reportsButton)

# زر التصورات
$vizButton = New-Object System.Windows.Forms.Button
$vizButton.Text = "📊 إنشاء التصورات"
$vizButton.Font = New-Object System.Drawing.Font("Segoe UI", 10)
$vizButton.BackColor = [System.Drawing.Color]::FromArgb(155, 89, 182)
$vizButton.ForeColor = [System.Drawing.Color]::White
$vizButton.Size = New-Object System.Drawing.Size(200, 40)
$vizButton.Location = New-Object System.Drawing.Point(350, 280)
$form.Controls.Add($vizButton)

# زر اختبار النظام
$testButton = New-Object System.Windows.Forms.Button
$testButton.Text = "🧪 اختبار النظام"
$testButton.Font = New-Object System.Drawing.Font("Segoe UI", 10)
$testButton.BackColor = [System.Drawing.Color]::FromArgb(52, 152, 219)
$testButton.ForeColor = [System.Drawing.Color]::White
$testButton.Size = New-Object System.Drawing.Size(200, 40)
$testButton.Location = New-Object System.Drawing.Point(600, 280)
$form.Controls.Add($testButton)

# منطقة المعلومات
$infoBox = New-Object System.Windows.Forms.RichTextBox
$infoBox.Location = New-Object System.Drawing.Point(50, 350)
$infoBox.Size = New-Object System.Drawing.Size(800, 180)
$infoBox.BackColor = [System.Drawing.Color]::White
$infoBox.BorderStyle = "FixedSingle"
$infoBox.ReadOnly = $true
$infoBox.Font = New-Object System.Drawing.Font("Segoe UI", 10)
$infoBox.Text = @"

📌 دليل استخدام أدوات MARKO BI:

1. تأكد من وجود بيانات نظيفة في:
   C:\MARKO\data\cleaned\

2. انقر على 'تحليل البيانات باستخدام BI' للبدء

3. استخدم الأزرار المتخصصة لكل أداة:
   • Power BI: لتصدير ملفات CSV جاهزة للاستيراد
   • Tableau: لتصدير ملفات Tableau
   • SQL: لحفظ البيانات في قاعدة بيانات
   • التقارير: لإنشاء تقارير تحليلية
   • التصورات: لإنشاء مخططات تفاعلية

4. الملفات المنشأة ستكون في:
   C:\MARKO\exports\

5. لاختبار النظام، انقر على 'اختبار النظام'

📞 للمساعدة:
   - تأكد من تثبيت pandas: pip install pandas
   - تحقق من وجود ملفات في C:\MARKO\bi_tools\
   - افحص مجلد exports\ للنتائج
"@

$form.Controls.Add($infoBox)

# عرض النموذج
$form.Add_Shown({$form.Activate()})
[void]$form.ShowDialog()