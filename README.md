# Wetter und Verkehr in Zürich

Gruppenprojekt im Modul Applied Research Methods (MSc REFM, ZHAW), quantitativer Teil.

**Forschungsfrage:** Wie stark beeinflusst das Wetter den Fuss-, Velo- und Autoverkehr in Zürich – und reagieren die
drei Verkehrsarten unterschiedlich darauf?

**Hypothesen**
- **H1:** Niederschlag senkt den Veloverkehr am stärksten, den Fussverkehr schwächer, den MIV kaum.
- **H2:** Höhere Temperaturen erhöhen Velo- und Fussverkehr.
- **H3:** Am Wochenende ist der Verkehr wetterempfindlicher als unter der Woche.

**Zeitraum:** 01.01.2023 bis 31.12.2025. Auswertungen und Grafiken zeigen jeweils das ganze Jahr, nicht einen einzelnen Monat.

**Daten für die Gruppe:** Die gemeinsamen Dateien liegen in `data/share/` und kommen mit dem Klon von GitHub.
`python scripts/lade_sqlite.py` baut daraus `db/verkehr_wetter.db`. Das Schema steht in `db/schema.sql`.
SQLite ist die gemeinsame Datenbank. PostgreSQL später nur durch Austausch von `DATABASE_URL`, die Tabellen bleiben dieselben.
Die MIV-Jahresdateien der Stadt sind rund 450 MB und passen nicht in GitHub. Im Repository liegen darum acht Zählstellen, nicht die vollen MIV-Dateien.

**Datenquellen:** Open Data Zürich (CKAN-API: Fuss-/Velozählungen, MIV-Zählungen), Open-Meteo Historical Weather API,
Python-Package `holidays` (Feiertage ZH).

## Reihenfolge der Notebooks

Die Notebooks bauen aufeinander auf und werden in dieser Reihenfolge von oben nach unten ausgeführt
(Restart & Run All):

| Nr. | Notebook | Inhalt | Prozessmodell (SW07) |
|---|---|---|---|
| 1 | [notebooks/01_datenbeschaffung.ipynb](notebooks/01_datenbeschaffung.ipynb) | Web-APIs (CKAN, Open-Meteo), Download 2023–2025 nach `data/share/` | 1–3 |
| 2 | [notebooks/02_aufbereitung_und_datenbank.ipynb](notebooks/02_aufbereitung_und_datenbank.ipynb) | Bereinigung, neue Variablen, Datenbank, SQL-Queries | 4 |
| 3 | [notebooks/03_eda_und_karte.ipynb](notebooks/03_eda_und_karte.ipynb) | EDA nach vier Quadranten, Karten | 5 |
| 4 | [notebooks/04_statistische_tests.ipynb](notebooks/04_statistische_tests.ipynb) | t-Tests, ANOVA, Chi-Quadrat, Korrelation | 6–7 |
| 5 | [notebooks/05_modelle.ipynb](notebooks/05_modelle.ipynb) | Lineare Regression, Regression Tree, Random Forest | 6–8 |

## Projektstruktur

```
.
├── CLAUDE.md                   # Verweis auf die verbindlichen Projektvorgaben
├── README.md
├── requirements.txt
├── .env.example                # DATABASE_URL=sqlite:///db/verkehr_wetter.db
├── .gitignore
├── data/
│   ├── share/                  # Daten 2023–2025 aus Notebook 01 (im Git, Cache der Downloads)
│   ├── raw/                    # lokale Zwischenablage (nicht im Git)
│   └── processed/              # Tageswerte und Zählstellen aus Notebook 02 (CSV)
├── db/                         # schema.sql, schema_tageswerte.sql und SQLite-Datei (Datei nicht im Git)
├── scripts/
│   └── lade_sqlite.py          # baut db/verkehr_wetter.db aus data/share
├── src/
│   ├── api.py                  # CKAN- und Open-Meteo-Abfragen
│   ├── db.py                   # Engine aus DATABASE_URL, Schema, Lesen/Schreiben
│   └── features.py             # Zeit-, Feiertags- und Wettervariablen
├── notebooks/                  # 01 bis 05 (siehe oben)
├── figures/                    # Grafiken (PNG) und Karten (HTML)
└── docs/
    └── punkte_nachweis.md      # pro Kriterium: wo erfüllt
```

## Setup

### Variante A: GitHub Codespaces (VS Code im Browser)
Der Dev-Container (`.devcontainer/devcontainer.json`, **Python 3.14** wie lokal) führt beim Erstellen
`scripts/setup_codespace.sh` aus: Pakete aus `requirements.txt` installieren, `.env` anlegen und die Datenbank aufbauen
(Notebook 02 läuft einmal im Hintergrund). Das dauert beim ersten Start einige Minuten.

- Neuer Codespace: auf GitHub den richtigen Branch wählen, dann **Code → Codespaces → Create codespace**.
- Bestehender Codespace mit altem Python (z. B. 3.11 oder 3.13): Befehlspalette (`F1`) →
  **Codespaces: Full Rebuild Container**, oder den Codespace löschen und neu erstellen.
- Kernel: **Python 3.14** (`/usr/local/bin/python`) wählen.

### Variante B: lokal mit virtuellem Environment

```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env        # Windows: copy .env.example .env
```

Empfohlen ist Python 3.14 (wie im Dev-Container). Mindestens Python 3.12, weil `pyproj==3.8.0` ältere Versionen
nicht unterstützt.

### Kernel in VS Code wählen
1. Notebook öffnen.
2. Oben rechts auf **Select Kernel** klicken.
3. **Python Environments** wählen und den Interpreter der Umgebung auswählen (Codespace: Python 3.14 unter
   `/usr/local/bin/python`; lokal: `.venv`).
4. Prüfen: Die erste Code-Zelle läuft ohne `ModuleNotFoundError`.

## Datenbank

Die Verbindung kommt aus `DATABASE_URL` in `.env` (SQLAlchemy). Standard ist SQLite (`db/verkehr_wetter.db`).
Für PostgreSQL wird nur diese Zeile geändert.

- `scripts/lade_sqlite.py` füllt die Rohdaten-Tabellen aus `data/share/` (Schema `db/schema.sql`).
- Notebook 02 legt danach die aufbereiteten Tabellen `day_info`, `station`, `fixed_set` und `daily_count` an
  (Schema `db/schema_tageswerte.sql`). Nach einem Neuaufbau der Datenbank Notebook 02 erneut ausführen.
- Analysedatensatz für die Notebooks 03–05: SQL-JOIN in Notebook 02, Abschnitt 17, oder
  `data/processed/tageswerte_analyse.csv` (nur gültige Tage der Zählstellen im festen Set).
- Notebook 03 schreibt zusätzlich `data/processed/tagesindex.csv` (Tagesindex je Verkehrsart mit Wetter, 1 Zeile pro
  Tag) und `data/processed/zaehlstellen_geo.csv` (Name, Standorttyp, Stadtkreis, Wetterempfindlichkeit). Die Geodaten
  (Standorte, Stadtkreise) holt es per WFS-API nach `data/share/geo_*.geojson`; ohne Internet nimmt es diese Dateien.
- Notebook 04 liest den Analysedatensatz ebenfalls per SQL und speichert alle Testergebnisse in
  `data/processed/testergebnisse.csv`.
- Notebook 05 (Training 2023–2024, Test 2025) speichert `data/processed/modellvergleich.csv` (R², RMSE, MAE je Modell)
  und `data/processed/wettereffekte_ols.csv` (Wettereffekte in %). Laufzeit rund 1.5 Minuten (Random-Forest-Tuning).

## Rohdaten

Notebook 01 lädt die Daten 2023–2025 per API nach `data/share/`. Die Dateien sind im Git; eine vorhandene Datei wird
nicht erneut heruntergeladen. Fehlt eine Datei, holt Notebook 01 sie neu (Fuss/Velo rund 40 MB pro Jahr, MIV wird
beim Lesen aus der 440–505 MB grossen Jahresdatei auf acht Zählstellen gefiltert).
