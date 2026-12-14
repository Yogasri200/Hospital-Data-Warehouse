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


# Load CSV
df = pd.read_csv("data/treatments.csv")

print(f"📄 Found {len(df)} treatment records")


# Create lookup dictionaries
cursor.execute("""
    SELECT patient_key, patient_id
    FROM hospital_dw.dim_patient
""")

patient_lookup = {
    patient_id: patient_key
    for patient_key, patient_id in cursor.fetchall()
}


cursor.execute("""
    SELECT doctor_key, doctor_id
    FROM hospital_dw.dim_doctor
""")

doctor_lookup = {
    doctor_id: doctor_key
    for doctor_key, doctor_id in cursor.fetchall()
}


cursor.execute("""
    SELECT treatment_key, treatment_type, department
    FROM hospital_dw.dim_treatment
""")

treatment_lookup = {
    (treatment_type, department): treatment_key
    for treatment_key, treatment_type, department in cursor.fetchall()
}


print("✅ Dimension lookups created")


# Load fact records
loaded = 0
skipped = 0

for _, row in df.iterrows():

    patient_key = patient_lookup.get(row["patient_id"])
    doctor_key = doctor_lookup.get(row["doctor_id"])

    treatment_key = treatment_lookup.get(
        (row["treatment"], row["department"])
    )

    # Check whether matching dimension records exist
    if patient_key is None:
        print(f"⚠️ Patient not found: {row['patient_id']}")
        skipped += 1
        continue

    if doctor_key is None:
        print(f"⚠️ Doctor not found: {row['doctor_id']}")
        skipped += 1
        continue

    if treatment_key is None:
        print(
            f"⚠️ Treatment combination not found: "
            f"{row['treatment']} - {row['department']}"
        )
        skipped += 1
        continue

    cursor.execute("""
        INSERT INTO hospital_dw.fact_treatment
        (
            treatment_id,
            patient_key,
            doctor_key,
            treatment_key,
            disease,
            treatment_date,
            cost
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (treatment_id) DO NOTHING
    """, (
        row["record_id"],
        patient_key,
        doctor_key,
        treatment_key,
        row["diagnosis"],
        row["date"],
        row["treatment_cost"]
    ))

    loaded += 1


conn.commit()

print(f"✅ Loaded {loaded} records into fact_treatment")
print(f"⚠️ Skipped {skipped} records")


cursor.close()
conn.close()

print("🎉 Fact table loading completed successfully!")
