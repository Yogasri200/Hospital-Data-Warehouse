SET search_path TO hospital_dw;

-- Patient Dimension
CREATE TABLE IF NOT EXISTS dim_patient (
    patient_key SERIAL PRIMARY KEY,
    patient_id VARCHAR(20) UNIQUE,
    patient_name VARCHAR(100),
    age INT,
    gender VARCHAR(20),
    blood_group VARCHAR(10)
);

-- Doctor Dimension
CREATE TABLE IF NOT EXISTS dim_doctor (
    doctor_key SERIAL PRIMARY KEY,
    doctor_id VARCHAR(20) UNIQUE,
    doctor_name VARCHAR(100),
    department VARCHAR(100),
    specialization VARCHAR(100),
    experience_years INT
);

-- Date Dimension
CREATE TABLE IF NOT EXISTS dim_date (
    date_key SERIAL PRIMARY KEY,
    full_date DATE UNIQUE,
    day INT,
    month INT,
    month_name VARCHAR(20),
    quarter INT,
    year INT,
    day_of_week VARCHAR(20),
    is_weekend BOOLEAN
);

-- Treatment Dimension
CREATE TABLE IF NOT EXISTS dim_treatment (
    treatment_key SERIAL PRIMARY KEY,
    treatment_type VARCHAR(100),
    department VARCHAR(100)
);