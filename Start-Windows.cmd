@echo off
cd /d "%~dp0"
if exist "dist\BilisimTerimleri\BilisimTerimleri.exe" (start "" "dist\BilisimTerimleri\BilisimTerimleri.exe" & exit /b 0)
py -3 app.py
if errorlevel 1 (
  python app.py
  if errorlevel 1 pause
)
