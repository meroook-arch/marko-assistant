Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$form = New-Object System.Windows.Forms.Form
$form.Text = "MARKO INTELLIGENCE SYSTEM v2.0"
$form.Size = New-Object System.Drawing.Size(1100, 750)
$form.BackColor = [System.Drawing.Color]::Black
$form.StartPosition = "CenterScreen"

# دالة مطورة تضمن ظهور الزر
function Create-Btn($txt, $x, $y) {
    $b = New-Object System.Windows.Forms.Button
    $b.Text = $txt
    $b.Size = New-Object System.Drawing.Size(220, 50)
    $b.Location = New-Object System.Drawing.Point($x, $y)
    $b.FlatStyle = "Flat"
    $b.ForeColor = [System.Drawing.Color]::Lime
    $b.BackColor = [System.Drawing.Color]::Black
    $b.Font = New-Object System.Drawing.Font("Tahoma", 10, [System.Drawing.FontStyle]::Bold)
    
    # أهم سطر للإصلاح:
    $b.Visible = $true 
    
    $b.Add_Click({ [System.Windows.Forms.MessageBox]::Show("تم تفعيل: $txt") })
    $form.Controls.Add($b)
}

# توزيع الأزرار الـ 12
$titles = @("UPLOAD", "CLEAN", "ANALYZE", "EXPORT", "Power BI", "SQL Server", "Tableau", "R Tool", "AI Assistant", "Reports", "Dashboard", "Settings")
$xPos = @(50, 300, 550, 800)
$yPos = @(100, 200, 300)

$i = 0
foreach ($y in $yPos) {
    foreach ($x in $xPos) {
        if ($i -lt $titles.Length) {
            Create-Btn $titles[$i] $x $y
            $i++
        }
    }
}

# إغلاق العمليات المعلقة عند القفل
$form.Add_FormClosing({ stop-process -id $PID })

Write-Host "✅ تم ضبط جميع الأزرار لتكون مرئية (Visible = True)" -ForegroundColor Cyan
$form.ShowDialog()
