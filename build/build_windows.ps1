Set-Location (Split-Path -Parent $PSScriptRoot)
py -3 -m pip install --upgrade pyinstaller
py -3 -m PyInstaller --noconfirm --clean --windowed --onedir --name BilisimTerimleri --add-data "data/seed_terms.json;data" --add-data "data/formulas.json;data" app.py
Write-Host "dist/BilisimTerimleri/BilisimTerimleri.exe icin UserData dizini calistirildiginda olusur."
