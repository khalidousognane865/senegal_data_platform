--Architecture de la plateforme de données:raw (donnée brutes) , staging (donnée transformée), intermediate (donnée enrichie), marts (donnée finale)
-- La Creation des schemas
CREATE SCHEMA IF NOT EXISTS ram;

CREATE SCHEMA IF NOT EXISTS staging;

CREATE SCHEMA IF NOT EXISTS intermediate;

CREATE SCHEMA IF NOT EXISTS marts;

--Creation des tables dans le schema raw
CREATE TABLE IF NOT EXISTS ram.meteo_horaire (
    ville VARCHAR(50) NOT NULL,
    observation_time TIMESTAMP NOT NULL,
    temperature_c DOUBLE PRECISION,
    wind_speed_ms DOUBLE PRECISION,
    precipitation_mm DOUBLE PRECISION,
    ingestion_time TIMESTAMP NOT NULL DEFAULT now () ,
    PRIMARY KEY (ville, observation_time)
);

