# Punkte-Nachweis

Pro Kriterium: wo es erfüllt ist (Notebook, Zelle, Grafik) und der Bezug zum Unterricht.
Wird laufend ergänzt. Leere Felder = noch nicht umgesetzt.

## Mindestanforderungen

| Nr. | Kriterium | Notebook | Zelle | Grafik / Datei | Bezug Unterricht (SW) |
|---|---|---|---|---|---|
| 1 | Datenbeschaffung per Web-API (und/oder Web Scraping) | 01 | Abschnitte 4–10 (CKAN `package_show`, `datastore_search`, `datastore_search_sql`; Direct Download der Jahres-CSVs; Open-Meteo-API) | data/share/fuss_velo_2023–2025, miv_2023–2025_auswahl, wetter_2023-2025.json | SW07 (Web-API: REST, Request/Response, JSON; Direct Download) |
| 2 | Datenaufbereitung (fehlende Werte, Duplikate, neue Variablen, Anreicherung) | 02 | Abschnitte 7–16 (Datentypen, `isna`, `duplicated`/`drop_duplicates`, Zeitumstellung, `melt`/`groupby` zu Tageswerten, Messfehler vs. Ausreisser mit IQR, ID-Wechsel, festes Set, `pd.cut`, `.assign`/`lambda`, Feiertage via `holidays`, MCAR/MAR, `.str.extract`, LV95 → WGS84, Skalenniveaus) | figures/aufbereitung_ausreisser_boxplot.png, data/processed/tageswerte_analyse.csv, data/processed/zaehlstellen.csv | SW08/SW09 (Data Cleaning, neue Variablen, Daten kombinieren); SW07 (Skalenniveaus); SW11 (Koordinatensysteme) |
| 3 | Speicherung in einer Datenbank | 02, 03 | NB02 Abschnitte 2–6 (Verbindung, CREATE TABLE, to_sql, 4 SQL-Abfragen mit JOIN, Weiterarbeit); NB02 Abschnitt 17 (CREATE TABLE der Tageswerte, to_sql, Analysedatensatz per JOIN über 4 Tabellen mit WHERE); NB03 Abschnitte 1, 2.4, 4.2, 6.2 (JOIN, GROUP BY, AVG/SUM/CASE) | db/schema.sql, db/schema_tageswerte.sql, scripts/lade_sqlite.py, db/verkehr_wetter.db | SW08 (SQLite-Beispiel) |
| 4 | Nicht-grafische und grafische EDA | 03 | Gliederung nach 4 Quadranten: Abschnitt 2 univariat nicht-grafisch (Mittelwert, Median, Modus, Quantile, Varianz, Std, Schiefe, Kurtosis, fehlende Werte/Ausreisser), 3 univariat grafisch (Zeitreihe, Histogramm, Dichteplot, Boxplot, QQ-Plot, Balkendiagramm), 4 multivariat nicht-grafisch (`pivot_table`, `crosstab`, Kovarianz- und Korrelationsmatrix, Varianzverhältnis), 5 multivariat grafisch (Boxplot, Streudiagramm, Hexbin, Bubble-Plot, Heatmap Wochentag × Monat, Korrelations-Heatmap, `pairplot`); Befund Abschnitt 8 | figures/eda_*.png (14 Grafiken), data/processed/tagesindex.csv | SW10 (EDA-Systematik, Schiefe Mittelwert vs. Median, QQ-Plot als Annahmenprüfung) |
| 5 | Multiple lineare Regression / Regression Tree / Random Forest | 05 | Abschnitt 2 einfache LR (Konfidenz- und Prognoseintervall), 3 multiple LR (OLS) je Verkehrsart mit Koeffiziententabelle, Effekten in %, Modellgleichung, Beispielprognose von Hand (3.1) und Annahmenprüfung (3.2: Residuen, QQ, VIF, Durbin-Watson); 4 Regression Tree mit Pruning per TimeSeriesSplit, `plot_tree` und Partitionsplot; 5 Random Forest mit Tuning und Permutation Importance | figures/modelle_einfache_regression.png, modelle_residuen.png, modelle_tree_pruning.png, modelle_baum_velo.png, modelle_partition_velo.png, modelle_rf_importance.png | SW13 (einfache → multiple LR → Tree → RF, Bagging, Pruning) |
| 6 | Modellevaluation mit Gütemassen (R², RMSE, MAE) | 05 | Abschnitt 6: R², RMSE (log und Anzahl), MAE, Bias auf Training und Test 2025 (chronologischer Split), Overfitting-Vergleich, OLS ohne Wetter als Referenz (Beitrag des Wetters), Prognose vs. Messung 2025 | figures/modelle_prognose_2025.png, data/processed/modellvergleich.csv | SW13 (Goodness-of-Fit, Train/Test, Overfitting); chronologischer Split als begründete Abweichung |
| 7 | Interpretation der Modellresultate und Gütemasse | 05 | Interpretationen nach jedem Modell, Abschnitt 7 (Gütemasse konkret, Vor-/Nachteile-Tabelle aus dem Unterricht mit unseren Resultaten, Antwort auf die Forschungsfrage, Korrelation ≠ Kausalität), Abschnitt 8 Befund mit H1–H3 | data/processed/wettereffekte_ols.csv | SW13 |
| 8 | Material für Moodle (ZIP) | – | | | |

## Zusatzpunkte

| Nr. | Kriterium | Notebook | Zelle | Grafik / Datei | Bezug Unterricht (SW) |
|---|---|---|---|---|---|
| Z1 | Kreativität | 03, 04, 05 | NB03 Abschnitt 1.1 (Verkehrsindex: Tageswert / Mittel der Zählstelle, macht Fuss/Velo/MIV vergleichbar); NB03 4.5 (Wetterempfindlichkeit je Zählstelle, Regentag vs. trocken innerhalb gleicher Wochentage und Jahreszeiten); NB03 6.6 (Karte der Wetterempfindlichkeit, statisch und interaktiv); NB04 6.1 (Korrelation innerhalb der Jahreszeiten), η², Bonferroni; NB05 3.3 (gepooltes OLS mit Interaktionen Regen × Verkehrsart und Regen × Wochenende, Wald-Tests für H1/H3); NB05 5.2 (Partial Dependence); NB05 Abschnitt 6 (OLS ohne Wetter als Referenz: Anteil der Restschwankung, den das Wetter erklärt) | figures/karte_wetterempfindlichkeit.png/.html, figures/modelle_partial_dependence.png | nicht im Unterricht → Kreativität |
| Z2 | MySQL/PostgreSQL + SQL-Abfragen aus Python | 02 | | | |
| Z3 | Geografische Daten integrieren und visualisieren | 03 | Abschnitt 6: WFS-API (GeoJSON) für Standorte und Stadtkreise, Punkte aus LV95 (EPSG:2056) → WGS84 (EPSG:4326) mit `.to_crs()`, Namen per LEFT JOIN, Standorttyp mit `.str.contains`, Point-in-Polygon (`gpd.sjoin`, Stadtkreise), statische Karte (geopandas/matplotlib) und interaktive Karte (folium) | figures/karte_zaehlstellen.png/.html, data/share/geo_standorte.geojson, data/share/geo_stadtkreise.geojson, data/processed/zaehlstellen_geo.csv | SW11 (Koordinatensysteme, Vektordaten, Point-in-Polygon); SW09 (String-Methoden) |
| Z4 | Chi-Quadrat-Test, ANOVA oder Korrelationsanalyse mit p-Wert | 04 | Alle drei plus t-Tests, je im 5-Schritte-Schema mit α = 0.05 vorab und Annahmenprüfung: Abschnitt 2 unabhängiger t-Test (QQ-Plot, Varianzverhältnis < 4, Levene, Welch; getrennt nach Werktag/Wochenende), 3 gepaarter t-Test (Zählstellen), 4 ANOVA (η², Welch-ANOVA, Kruskal-Wallis), 5 Chi-Quadrat (erwartete Häufigkeiten ≥ 5), 6 Pearson mit Spearman als Robustheitscheck und 6.1 Korrelation innerhalb der Jahreszeiten (Störvariable), 7 Übersicht mit Bonferroni | figures/tests_*.png (5 Grafiken), data/processed/testergebnisse.csv | SW12 (t-Tests, ANOVA, Chi-Quadrat, Pearson, Fehler 1./2. Art, Glace/Sonnenbrand); η², Bonferroni, Saison-Kontrolle → Kreativität |
| Z5 | Mehr als ein Modell für Vorhersagen | 05 | Vier Modelle (einfache LR, multiple LR, Regression Tree, Random Forest) je Verkehrsart, Vergleichstabelle Abschnitt 6 (R² Test Velo: OLS 0.88, Tree 0.86, RF 0.91) | figures/modelle_prognose_2025.png, data/processed/modellvergleich.csv | SW13 |

## Limitationen

Laufend ergänzen, sobald sie in der Analyse sichtbar werden.

- Open-Meteo liefert modellbasierte Werte (Reanalyse) für einen einzigen Punkt; er steht für die ganze Stadt.
- Fussverkehr wird nur an wenigen Zählstellen erfasst (Zählstellen mit Fussdaten 2023/2024/2025: 15 / 3 / 3 von
  46 / 27 / 28). Im festen Set (≥ 90 % gültige Tage in jedem Jahr) bleibt **eine** Fusszählstelle (3015); 3279 ist ab
  Dezember 2024 defekt → Aussagen zum Fussverkehr gelten für einen Standort.
- Velo-Set: 13 Zählstellen, teils nahe beieinander (2989/4241/4249 innerhalb ~20 m, 732/1037 ~30 m; getrennte Zähler).
- Ausfälle der Fusszählstelle 3015 direkt nach starkem Schneefall (4 Tage) sind MAR → der Schnee-Effekt beim
  Fussverkehr wird eher unterschätzt. Velo/MIV: Ausfälle ohne Bezug zum Wetter (eher MCAR).
- Tage mit 90 bis < 100 % der Intervalle gelten als vollständig; ihre Tagessumme ist leicht zu tief (MIV 247, Velo 31,
  Fuss 24 Tage), weil fehlende Werte nicht geschätzt werden.
- ID-Wechsel am selben Standort: 60 → 4262, 3598 → 4270, 4268 → 4269 zusammengeführt; 3008 → 4267 nicht (Niveau 43 %).
- Feiertage nur laut Package `holidays` (CH, ZH): 9 pro Jahr, ohne Berchtoldstag.
- Messausfälle erscheinen als fehlende Zeilen (nicht als NaN): Zählstellen mit weniger als 90 % der Viertelstunden
  eines Jahres 2023/2024/2025: 25 / 3 / 9; Ausschluss unvollständiger Zählstellen reduziert die Stichprobe.
- Die Fusszählstellen wechseln stark zwischen den Jahren (vollständige Zählstellen-Tage 2023/2024/2025:
  1'720 / 1'056 / 812) → Jahresvergleiche nur mit festem Set von Zählstellen.
- MIV nur an 8 ausgewählten Zählstellen (MIV-Jahresdateien ~450 MB); von der Stadt imputierte Stunden (520) und
  fehlende Stunden (2'936) werden nicht als Messwerte verwendet.
- Fusszählstelle 3015 (Cassiopeiasteg) hat Freizeitcharakter (Index Sonntag 162, Werktage 80–89) → der Fussverkehr
  wird als Fallbeispiel behandelt, nicht als Aussage für die Stadt (Notebook 03, Abschnitt 4.1).
- Räumliche Abdeckung: Velozählstellen nur in den Kreisen 1, 2, 4, 5, 6 und 9, keine in den Kreisen 3, 7, 8, 10–12;
  MIV-Zählstellen meist nahe der Stadtgrenze (Notebook 03, Abschnitt 6.4).
- Regentage sind ungleich über die Jahreszeiten verteilt (starker Regen Winter 19 %, Frühling bis Herbst 28–30 %) →
  einfache Vergleiche Regen vs. trocken sind durch die Jahreszeit verzerrt; Wetterempfindlichkeit darum innerhalb
  gleicher Wochentage und Jahreszeiten, aber nicht für die Temperatur kontrolliert (Notebook 03, Abschnitte 4.3, 4.5).
- Schneetag = Schneefall über 0 cm im Modell (109 Tage); nur 41 Tage mit mindestens 1 cm.
- Niederschlagssummen 2023–2025 (1'498 / 1'405 / 1'268 mm) sind Modellwerte von Open-Meteo; ein Abgleich mit
  MeteoSchweiz-Messwerten ist offen.
- Tests behandeln Tage als unabhängig, die Tageswerte sind aber autokorreliert (Velo-Index mit dem Vortag 0.71, MIV mit
  dem Vorwochentag 0.75) → p-Werte zu optimistisch; die Entscheide halten wegen grosser Teststatistiken (Notebook 04,
  Abschnitt 1.1). Normalverteilung nur annähernd (MIV zweigipflig: Werktag/Wochenende).
- 23 Haupttests → Gefahr zufälliger Signifikanz (Fehler 1. Art); alle 15 signifikanten Tests halten auch nach
  Bonferroni (Notebook 04, Abschnitt 7).
- Modelle: Residuen autokorreliert (Durbin-Watson Velo 0.99, MIV 0.93) → Standardfehler zu klein; untere Ausreisser
  (Schiefe der Residuen MIV −4.7); Temperatur und Monat überschneiden sich (VIF 6.3) (Notebook 05, Abschnitt 3.2).
- Fussprognose 2025 rund 8–10 % zu tief: 2025 war am Cassiopeiasteg mehr los als 2023–2024 (Trend, den das Modell nicht
  kennt); Rückrechnung mit exp() unterschätzt Mittelwerte leicht (Notebook 05, Abschnitt 6).
- Chronologischer Split (Training 2023–2024, Test 2025) statt zufällig 80/20 wie im Unterricht, weil Tageswerte
  autokorreliert sind (Notebook 05, Abschnitt 1).
- Zeitbezug: Die Zeitstempel sind Lokalzeit (Europe/Zurich). Nachweis: Die Stunde 02:00–02:59 kommt am letzten
  Oktobersonntag doppelt vor, im März fehlt sie (Notebook 02, Abschnitt 8). Die wiederholte Stunde bleibt erhalten.
