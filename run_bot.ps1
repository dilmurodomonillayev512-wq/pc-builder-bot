$ErrorActionPreference = "Continue"
$BotDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $BotDir

$PythonExe = "C:\Users\AAA\AppData\Local\Programs\Python\Python315\python.exe"
$LogDir = Join-Path $BotDir "logs"
$LogFile = Join-Path $LogDir "bot.log"

if (-not (Test-Path $LogDir)) {
    New-Item -ItemType Directory -Path $LogDir -Force | Out-Null
}

while ($true) {
    if ((Test-Path $LogFile) -and ((Get-Item $LogFile).Length -gt 5MB)) {
        Move-Item -Path $LogFile -Destination (Join-Path $LogDir "bot.prev.log") -Force
    }

    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Add-Content -Path $LogFile -Value "[$timestamp] Starting bot.py..."

    & $PythonExe -u "bot.py" *>> $LogFile
    $exitCode = $LASTEXITCODE

    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Add-Content -Path $LogFile -Value "[$timestamp] bot.py exited with code $exitCode. Restarting in 5 seconds..."
    Start-Sleep -Seconds 5
}
