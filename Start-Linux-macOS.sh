#!/usr/bin/env sh
cd "$(dirname "$0")" || exit 1
if [ "$(uname -s)" = "Darwin" ] && [ -x './dist/BilisimTerimleri.app/Contents/MacOS/BilisimTerimleri' ]; then
  open './dist/BilisimTerimleri.app'; exit
fi
if [ -x './dist/BilisimTerimleri/BilisimTerimleri' ]; then
  exec './dist/BilisimTerimleri/BilisimTerimleri'
fi
exec python3 app.py
