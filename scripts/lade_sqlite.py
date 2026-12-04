"""Baut db/verkehr_wetter.db aus den Dateien in data/share. Ohne pandas, zeilenweise."""
import csv
import gzip
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARE = ROOT / "data" / "share"
DB_PATH = ROOT / "db" / "verkehr_wetter.db"
SCHEMA = ROOT / "db" / "schema.sql"
BATCH = 5000


def to_int(value):
    if value is None or value == "":
        return None
    return int(float(value))


def to_float(value):
    if value is None or value == "":
        return None
    return float(value)


def open_csv(path):
    if path.suffix == ".gz":
        handle = gzip.open(path, "rt", encoding="utf-8-sig", newline="")
    else:
        handle = path.open(encoding="utf-8-sig", newline="")
    return handle, csv.DictReader(handle)


def insert_foot_bike(connection):
    station = connection.cursor()
    count = connection.cursor()
    seen = set()
    batch = []
    total = 0
    for year in (2023, 2024, 2025):
        path = SHARE / f"fuss_velo_{year}.csv.gz"
        handle, reader = open_csv(path)
        try:
            for row in reader:
                station_id = row["FK_STANDORT"]
                if station_id not in seen:
                    station.execute(
                        "INSERT OR IGNORE INTO foot_bike_station (station_id, easting, northing) VALUES (?, ?, ?)",
                        (station_id, to_float(row["OST"]), to_float(row["NORD"])),
                    )
                    seen.add(station_id)
                batch.append((
                    station_id,
                    row["DATUM"],
                    1,
                    to_int(row["VELO_IN"]),
                    to_int(row["VELO_OUT"]),
                    to_int(row["FUSS_IN"]),
                    to_int(row["FUSS_OUT"]),
                ))
                if len(batch) >= BATCH:
                    insert_foot_bike_batch(connection, count, batch)
                    total += len(batch)
                    batch.clear()
                    if total % 200_000 == 0:
                        print(f"fuss/velo {total}", flush=True)
        finally:
            handle.close()
    if batch:
        insert_foot_bike_batch(connection, count, batch)
        total += len(batch)
    print(f"fuss/velo zeilen {total}, stellen {len(seen)}", flush=True)


def insert_foot_bike_batch(connection, cursor, batch):
    """Schreibt eine Charge. Die wiederholte Stunde bei der Zeitumstellung bekommt occurrence 2."""
    connection.execute("SAVEPOINT foot_bike_batch")
    try:
        cursor.executemany(
            """INSERT INTO foot_bike_count
               (station_id, measured_at, occurrence, bike_in, bike_out, foot_in, foot_out)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            batch,
        )
    except sqlite3.IntegrityError:
        connection.execute("ROLLBACK TO foot_bike_batch")
        for station_id, measured_at, _occurrence, bike_in, bike_out, foot_in, foot_out in batch:
            occurrence = cursor.execute(
                "SELECT COALESCE(MAX(occurrence), 0) + 1 FROM foot_bike_count WHERE station_id = ? AND measured_at = ?",
                (station_id, measured_at),
            ).fetchone()[0]
            cursor.execute(
                """INSERT INTO foot_bike_count
                   (station_id, measured_at, occurrence, bike_in, bike_out, foot_in, foot_out)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (station_id, measured_at, occurrence, bike_in, bike_out, foot_in, foot_out),
            )
    connection.execute("RELEASE foot_bike_batch")


def insert_weather(connection):
    payload = json.loads((SHARE / "wetter_2023-2025.json").read_text(encoding="utf-8"))
    daily = payload["daily"]
    rows = list(zip(
        daily["time"],
        daily["temperature_2m_mean"],
        daily["temperature_2m_max"],
        daily["precipitation_sum"],
        daily["rain_sum"],
        daily["snowfall_sum"],
        daily["sunshine_duration"],
        daily["wind_speed_10m_max"],
    ))
    connection.executemany(
        """INSERT INTO weather_day
           (day, temperature_mean_c, temperature_max_c, precipitation_mm, rain_mm,
            snowfall_cm, sunshine_seconds, wind_speed_max_kmh)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        rows,
    )
    print(f"wetter tage {len(rows)}", flush=True)


def insert_miv(connection):
    handle, reader = open_csv(SHARE / "miv_stationen_auswahl.csv")
    stations = list(reader)
    handle.close()
    connection.executemany(
        """INSERT INTO miv_station
           (station_id, station_name, easting, northing, selection_order)
           VALUES (?, ?, ?, ?, ?)""",
        [
            (row["ZSID"], row["ZSName"], float(row["EKoord"]), float(row["NKoord"]), int(row["reihenfolge"]))
            for row in stations
        ],
    )
    total = 0
    batch = []
    loaded_years = []
    cursor = connection.cursor()
    for year in (2023, 2024, 2025):
        path = SHARE / f"miv_{year}_auswahl.csv.gz"
        if not path.exists():
            print(f"miv {year} fehlt noch", flush=True)
            continue
        loaded_years.append(str(year))
        handle, reader = open_csv(path)
        try:
            for row in reader:
                batch.append((
                    row["ZSID"],
                    row["Richtung"],
                    row["MessungDatZeit"],
                    1,
                    to_int(row["AnzFahrzeuge"]),
                    row["AnzFahrzeugeStatus"] or None,
                ))
                if len(batch) >= BATCH:
                    insert_miv_batch(connection, cursor, batch)
                    total += len(batch)
                    batch.clear()
        finally:
            handle.close()
    if batch:
        insert_miv_batch(connection, cursor, batch)
        total += len(batch)
    print(f"miv zeilen {total}, stellen {len(stations)}, jahre {', '.join(loaded_years)}", flush=True)
    return loaded_years


def insert_miv_batch(connection, cursor, batch):
    connection.execute("SAVEPOINT miv_batch")
    try:
        cursor.executemany(
            """INSERT INTO miv_count
               (station_id, direction, measured_at, occurrence, vehicle_count, measure_status)
               VALUES (?, ?, ?, ?, ?, ?)""",
            batch,
        )
    except sqlite3.IntegrityError:
        connection.execute("ROLLBACK TO miv_batch")
        for station_id, direction, measured_at, _occurrence, vehicle_count, measure_status in batch:
            occurrence = cursor.execute(
                """SELECT COALESCE(MAX(occurrence), 0) + 1
                   FROM miv_count
                   WHERE station_id = ? AND direction = ? AND measured_at = ?""",
                (station_id, direction, measured_at),
            ).fetchone()[0]
            cursor.execute(
                """INSERT INTO miv_count
                   (station_id, direction, measured_at, occurrence, vehicle_count, measure_status)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (station_id, direction, measured_at, occurrence, vehicle_count, measure_status),
            )
    connection.execute("RELEASE miv_batch")


def main():
    if DB_PATH.exists():
        DB_PATH.unlink()
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA synchronous = NORMAL")
    connection.execute("PRAGMA journal_mode = DELETE")
    connection.executescript(SCHEMA.read_text(encoding="utf-8"))
    insert_weather(connection)
    insert_foot_bike(connection)
    miv_years = insert_miv(connection)
    connection.executemany(
        "INSERT INTO dataset_info (key, value) VALUES (?, ?)",
        [
            ("period", "2023-01-01 bis 2025-12-31"),
            ("foot_bike_source", "ted_taz_verkehrszaehlungen_werte_fussgaenger_velo"),
            ("miv_source", "sid_dav_verkehrszaehlung_miv_od2031, 8 Zaehlstellen"),
            ("miv_years_loaded", ", ".join(miv_years) if miv_years else "keine"),
            ("weather_source", "Open-Meteo archive, 47.37/8.55, Europe/Zurich"),
        ],
    )
    connection.commit()
    connection.close()
    print(f"datenbank {DB_PATH} {DB_PATH.stat().st_size}", flush=True)


if __name__ == "__main__":
    main()
