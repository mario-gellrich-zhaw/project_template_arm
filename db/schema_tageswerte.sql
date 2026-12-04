-- Abgeleitete Tabellen aus Notebook 02 (Phase 3): Tageswerte, Kalender/Wetter, Zaehlstellen, festes Set.
-- Gleiches SQL fuer SQLite und PostgreSQL. Notebook 02 legt die Tabellen bei jedem Lauf neu an.
-- Wahrheitswerte als INTEGER 0/1, Datum als ISO-Text (wie in schema.sql).

DROP TABLE IF EXISTS daily_count;
DROP TABLE IF EXISTS fixed_set;
DROP TABLE IF EXISTS station;
DROP TABLE IF EXISTS day_info;

CREATE TABLE day_info (
    day TEXT PRIMARY KEY,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    season TEXT NOT NULL,
    weekday INTEGER NOT NULL,
    weekday_name TEXT NOT NULL,
    weekend INTEGER NOT NULL,
    holiday INTEGER NOT NULL,
    holiday_name TEXT,
    temperature_mean_c REAL,
    temperature_max_c REAL,
    temp_class TEXT,
    precipitation_mm REAL,
    rain_mm REAL,
    rain_day INTEGER NOT NULL,
    rain_category TEXT NOT NULL,
    snowfall_cm REAL,
    snow INTEGER NOT NULL,
    sunshine_h REAL,
    wind_speed_max_kmh REAL
);

CREATE TABLE station (
    station_id TEXT PRIMARY KEY,
    source TEXT NOT NULL,
    modes TEXT NOT NULL,
    name TEXT,
    street TEXT,
    easting REAL NOT NULL,
    northing REAL NOT NULL,
    lon REAL NOT NULL,
    lat REAL NOT NULL
);

CREATE TABLE fixed_set (
    mode TEXT NOT NULL,
    station_id TEXT NOT NULL,
    PRIMARY KEY (mode, station_id),
    FOREIGN KEY (station_id) REFERENCES station (station_id)
);

CREATE TABLE daily_count (
    station_id TEXT NOT NULL,
    day TEXT NOT NULL,
    mode TEXT NOT NULL,
    traffic_count INTEGER NOT NULL,
    n_valid INTEGER NOT NULL,
    n_expected INTEGER NOT NULL,
    complete INTEGER NOT NULL,
    measurement_error INTEGER NOT NULL,
    valid INTEGER NOT NULL,
    outlier_iqr INTEGER NOT NULL,
    in_fixed_set INTEGER NOT NULL,
    PRIMARY KEY (station_id, day, mode),
    FOREIGN KEY (station_id) REFERENCES station (station_id),
    FOREIGN KEY (day) REFERENCES day_info (day)
);
