#!/usr/bin/env bash
# Richtet einen GitHub Codespace für das Projekt ein (läuft automatisch beim Erstellen, siehe .devcontainer).
# 1. Pakete aus requirements.txt installieren (gleiche Versionen wie lokal, Python 3.14)
# 2. .env aus .env.example anlegen, falls sie fehlt
# 3. Datenbank aufbauen: Notebook 02 einmal im Hintergrund ausführen. Es ruft scripts/lade_sqlite.py auf
#    (Rohtabellen aus data/share) und legt die aufbereiteten Tabellen für die Notebooks 03–05 an.
#    Die Ausgabe landet in /tmp, das Notebook im Repository bleibt unverändert.
set -euo pipefail
cd "$(dirname "$0")/.."

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if [ ! -f .env ]; then
    cp .env.example .env
fi

echo "Datenbank aufbauen (Notebook 02, dauert einige Minuten) ..."
if python -m jupyter nbconvert --to notebook --execute notebooks/02_aufbereitung_und_datenbank.ipynb \
        --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1800 \
        --output-dir /tmp --output setup_02.ipynb; then
    echo "Fertig: Datenbank db/verkehr_wetter.db ist bereit."
else
    echo "Hinweis: Datenbank nicht vollständig aufgebaut. Notebook 02 einmal von Hand ausführen."
fi
