@echo off
title Uninstall Resume Analyzer
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$n='Resume Analyzer'; Get-Process -Name $n -EA SilentlyContinue | Stop-Process -Force;" ^
  "Remove-Item (Join-Path $env:LOCALAPPDATA \"Programs\$n\") -Recurse -Force -EA SilentlyContinue;" ^
  "Remove-Item (Join-Path ([Environment]::GetFolderPath('Desktop')) \"$n.lnk\") -EA SilentlyContinue;" ^
  "Remove-Item (Join-Path ([Environment]::GetFolderPath('Programs')) \"$n.lnk\") -EA SilentlyContinue;" ^
  "Write-Host 'Resume Analyzer removed. Your settings are kept in %APPDATA%\ResumeAnalyzer.'"
pause
