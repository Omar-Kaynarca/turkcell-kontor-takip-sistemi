@echo off
REM Basit Masaüstü Kısayol Oluşturucu - Powershell Versiyonu

setlocal enabledelayedexpansion

echo.
echo Turkcell Kontor Takip Sistemi - Masaüstü Kısayolu Olusturuluyor...
echo.

REM Mevcut dizini al
set "SCRIPT_DIR=%~dp0"

REM Masaüstü yolunu bul
for /f "tokens=3*" %%A in ('reg query "HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders" /v Desktop') do set "DESKTOP=%%A"

REM PowerShell ile kısayol oluştur
powershell -NoProfile -Command ^
"$DesktopPath = '%DESKTOP%'; ^
$LinkPath = Join-Path -Path $DesktopPath -ChildPath 'Turkcell Kontor Takip.lnk'; ^
$TargetPath = 'python.exe'; ^
$Arguments = '%SCRIPT_DIR%main.py'; ^
$WshShell = New-Object -ComObject WScript.Shell; ^
$Shortcut = $WshShell.CreateShortcut($LinkPath); ^
$Shortcut.TargetPath = $TargetPath; ^
$Shortcut.Arguments = $Arguments; ^
$Shortcut.WorkingDirectory = '%SCRIPT_DIR%'; ^
$Shortcut.Description = 'Turkcell Kontor Takip Sistemi'; ^
$Shortcut.IconLocation = 'C:\Windows\System32\python.exe'; ^
$Shortcut.Save(); ^
Write-Host 'Masaüstüne kısayol başarıyla oluşturuldu!' -ForegroundColor Green; ^
Write-Host 'Yer: ' $LinkPath -ForegroundColor Cyan"

echo.
echo Tamamlandı!
echo.
pause
