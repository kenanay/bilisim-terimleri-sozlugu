#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m pip install --upgrade pyinstaller
python3 -m PyInstaller --noconfirm --clean --windowed --onedir --name BilisimTerimleri --add-data 'data/seed_terms.json:data' --add-data 'data/formulas.json:data' app.py
