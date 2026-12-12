#!/bin/bash
# Signiert alle Kurzbefehle aus src/ nach shortcuts/ (nur auf dem Mac, iCloud-Anmeldung nötig).
# Signs all shortcuts from src/ into shortcuts/ (Mac only, requires iCloud sign-in).
cd "$(dirname "$0")"
mkdir -p shortcuts
for f in src/*.shortcut; do
  shortcuts sign --mode anyone --input "$f" --output "shortcuts/$(basename "$f")" 2>/dev/null && echo "OK: $(basename "$f")"
done
