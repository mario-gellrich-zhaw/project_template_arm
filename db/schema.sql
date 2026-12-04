-- Gemeinsames Schema fuer SQLite und PostgreSQL.
-- Englische Bezeichner. Zeitstempel als ISO-Text, damit beide Datenbanken dieselben Werte tragen.

CREATE TABLE foot_bike_station (
    station_id TEXT PRIMARY KEY,
    easting REAL,
    northing REAL
);

CREATE TABLE foot_bike_count (
    station_id TEXT NOT NULL,
    measured_at TEXT NOT NULL,
    occurrence INTEGER NOT NULL,
    bike_in INTEGER,
    bike_out INTEGER,
    foot_in INTEGER,
    foot_out INTEGER,
    PRIMARY KEY (station_id, measured_at, occurrence),
    FOREIGN KEY (station_id) REFERENCES foot_bike_station (station_id)
);

CREATE TABLE miv_station (
    station_id TEXT PRIMARY KEY,
    station_name TEXT NOT NULL,
    easting REAL,
    northing REAL,
    selection_order INTEGER NOT NULL
);

CREATE TABLE miv_count (
    station_id TEXT NOT NULL,
    direction TEXT NOT NULL,
    measured_at TEXT NOT NULL,
    occurrence INTEGER NOT NULL,
    vehicle_count INTEGER,
    measure_status TEXT,
    PRIMARY KEY (station_id, direction, measured_at, occurrence),
    FOREIGN KEY (station_id) REFERENCES miv_station (station_id)
);

CREATE TABLE weather_day (
    day TEXT PRIMARY KEY,
    temperature_mean_c REAL,
    temperature_max_c REAL,
    precipitation_mm REAL,
    rain_mm REAL,
    snowfall_cm REAL,
    sunshine_seconds REAL,
    wind_speed_max_kmh REAL
);

CREATE TABLE dataset_info (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE INDEX idx_foot_bike_count_time ON foot_bike_count (measured_at);
CREATE INDEX idx_miv_count_time ON miv_count (measured_at);
