function Load-Language {
    param([string]$lang = "ar")
    $langPath = "C:\MARKO\langs\$lang.json"
    if (Test-Path $langPath) {
        return Get-Content $langPath | ConvertFrom-Json
    }
    return $null
}
function Switch-Language {
    param([string]$newLang)
    
    $configPath = "C:\MARKO\config.json"
    if (Test-Path $configPath) {
        $config = Get-Content $configPath | ConvertFrom-Json
        $config.language = $newLang
        $config | ConvertTo-Json | Out-File -FilePath $configPath -Encoding UTF8
        Write-Host "تم تغيير اللغة إلى $newLang" -ForegroundColor Green
        return $true
    }
    return $false
}

function Get-CurrentLanguage {
    $configPath = "C:\MARKO\config.json"
    if (Test-Path $configPath) {
        $config = Get-Content $configPath | ConvertFrom-Json
        return $config.language
    }
    return "ar"
}
