-- ==========================================
-- IoT Sensor Monitoring Dashboard
-- Database Schema
-- PostgreSQL
-- ==========================================


-- 1. Create Sensors Table

CREATE TABLE IF NOT EXISTS sensors (

    id SERIAL PRIMARY KEY,

    sensor_code VARCHAR(50) UNIQUE NOT NULL,

    facility_name VARCHAR(100) NOT NULL,

    room_name VARCHAR(100) NOT NULL,

    status VARCHAR(20) NOT NULL DEFAULT 'active',

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT valid_sensor_status
        CHECK (status IN ('active', 'inactive', 'maintenance'))

);


-- 2. Create Readings Table

CREATE TABLE IF NOT EXISTS readings (

    id BIGSERIAL PRIMARY KEY,

    sensor_id INTEGER NOT NULL,

    temperature NUMERIC(6,2) NOT NULL,

    humidity NUMERIC(5,2) NOT NULL,

    co2 INTEGER NOT NULL,

    recorded_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_sensor
        FOREIGN KEY (sensor_id)
        REFERENCES sensors(id)
        ON DELETE RESTRICT,

    CONSTRAINT valid_temperature
        CHECK (temperature BETWEEN -40 AND 125),

    CONSTRAINT valid_humidity
        CHECK (humidity BETWEEN 0 AND 100),

    CONSTRAINT valid_co2
        CHECK (co2 BETWEEN 0 AND 100000)

);


-- 3. Create Indexes

CREATE INDEX IF NOT EXISTS idx_readings_sensor_id
ON readings(sensor_id);

CREATE INDEX IF NOT EXISTS idx_readings_recorded_at
ON readings(recorded_at);

CREATE INDEX IF NOT EXISTS idx_readings_sensor_time
ON readings(sensor_id, recorded_at DESC);