SET search_path TO hospital_dw;

CREATE TABLE IF NOT EXISTS fact_appointment (
    appointment_key SERIAL PRIMARY KEY,

    patient_key INT REFERENCES dim_patient(patient_key),
    doctor_key INT REFERENCES dim_doctor(doctor_key),
    treatment_key INT REFERENCES dim_treatment(treatment_key),
    date_key INT REFERENCES dim_date(date_key),

    appointment_id VARCHAR(20) UNIQUE,

    appointment_status VARCHAR(50),

    waiting_time_minutes INT,

    consultation_duration_minutes INT,

    treatment_cost DECIMAL(10,2)
);