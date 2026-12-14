import psycopg2
import pandas as pd

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="hospital_dw",
    user="postgres",
    password="suba2006"
)

cursor = conn.cursor()

print("✅ Connected to PostgreSQL!")
print("📊 Database: hospital_dw")


# -----------------------------
# LOAD PATIENTS
# -----------------------------
def load_patients():

    df = pd.read_csv("data/patients.csv")

    for _, row in df.iterrows():

        cursor.execute("""
            INSERT INTO hospital_dw.dim_patient
            (patient_id, patient_name, age, gender, blood_group)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            row["patient_id"],
            row["name"],
            row["age"],
            row["gender"],
            row["blood_group"]
        ))

    conn.commit()

    print(f"✅ Loaded {len(df)} patients into dim_patient")


# -----------------------------
# LOAD DOCTORS
# -----------------------------
def load_doctors():

    df = pd.read_csv("data/doctors.csv")

    for _, row in df.iterrows():

        cursor.execute("""
            INSERT INTO hospital_dw.dim_doctor
            (doctor_id, doctor_name, department, specialization, experience_years)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            row["doctor_id"],
            row["name"],
            row["department"],
            row["specialization"],
            row["experience_years"]
        ))

    conn.commit()

    print(f"✅ Loaded {len(df)} doctors into dim_doctor")


# -----------------------------
# RUN LOADERS
# -----------------------------

# Patients are already loaded, so DON'T run load_patients() again.

load_doctors()


# -----------------------------
# CLOSE CONNECTION
# -----------------------------
cursor.close()
conn.close()

print("🎉 Doctor data loaded successfully!")