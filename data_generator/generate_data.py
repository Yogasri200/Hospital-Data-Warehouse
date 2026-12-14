from faker import Faker
from datetime import datetime, timedelta
import random
import csv
import os

fake = Faker("en_IN")

# Number of records
NUM_PATIENTS = 500
NUM_DOCTORS = 50
NUM_APPOINTMENTS = 2000
NUM_TREATMENTS = 2000


# -----------------------------
# DATA LISTS
# -----------------------------

departments = [
    "Cardiology",
    "Neurology",
    "Orthopedics",
    "Pediatrics",
    "Dermatology",
    "General Medicine",
    "Gynecology",
    "ENT",
    "Oncology",
    "Gastroenterology"
]

specializations = {
    "Cardiology": "Cardiology",
    "Neurology": "Neurology",
    "Orthopedics": "Orthopedics",
    "Pediatrics": "Pediatrics",
    "Dermatology": "Dermatology",
    "General Medicine": "General Medicine",
    "Gynecology": "Gynecology",
    "ENT": "ENT",
    "Oncology": "Oncology",
    "Gastroenterology": "Gastroenterology"
}

blood_groups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

appointment_status = [
    "Scheduled",
    "Completed",
    "Cancelled",
    "No Show"
]

diagnoses = [
    "Hypertension",
    "Diabetes",
    "Migraine",
    "Asthma",
    "Fever",
    "Arthritis",
    "Gastritis",
    "Skin Allergy",
    "Heart Disease",
    "Back Pain",
    "Thyroid Disorder",
    "Respiratory Infection"
]

treatments = [
    "Medication",
    "Physiotherapy",
    "Surgery",
    "Regular Checkup",
    "Lifestyle Management",
    "Diagnostic Test",
    "Follow-up Treatment"
]


# -----------------------------
# PATIENT GENERATION
# -----------------------------

patients = []

for i in range(1, NUM_PATIENTS + 1):

    patient = {
        "patient_id": f"P{i:04d}",
        "name": fake.name(),
        "age": random.randint(1, 85),
        "gender": random.choice(["Male", "Female"]),
        "contact": fake.phone_number(),
        "blood_group": random.choice(blood_groups)
    }

    patients.append(patient)


# -----------------------------
# DOCTOR GENERATION
# -----------------------------

doctors = []

for i in range(1, NUM_DOCTORS + 1):

    department = random.choice(departments)

    doctor = {
        "doctor_id": f"D{i:04d}",
        "name": "Dr. " + fake.name(),
        "specialization": specializations[department],
        "department": department,
        "contact": fake.phone_number(),
        "experience_years": random.randint(1, 30)
    }

    doctors.append(doctor)


# -----------------------------
# APPOINTMENT GENERATION
# -----------------------------

appointments = []

start_date = datetime(2025, 1, 1)

for i in range(1, NUM_APPOINTMENTS + 1):

    patient = random.choice(patients)
    doctor = random.choice(doctors)

    appointment_date = start_date + timedelta(
        days=random.randint(0, 600)
    )

    appointment = {
        "appointment_id": f"A{i:05d}",
        "patient_id": patient["patient_id"],
        "doctor_id": doctor["doctor_id"],
        "date": appointment_date.strftime("%Y-%m-%d"),
        "time": f"{random.randint(9, 17):02d}:{random.choice([0, 15, 30, 45]):02d}",
        "status": random.choice(appointment_status),
        "reason": random.choice(diagnoses)
    }

    appointments.append(appointment)


# -----------------------------
# TREATMENT GENERATION
# -----------------------------

treatment_records = []

for i in range(1, NUM_TREATMENTS + 1):

    patient = random.choice(patients)
    doctor = random.choice(doctors)
    department = doctor["department"]

    treatment_date = start_date + timedelta(
        days=random.randint(0, 600)
    )

    record = {
        "record_id": f"T{i:05d}",
        "patient_id": patient["patient_id"],
        "doctor_id": doctor["doctor_id"],
        "diagnosis": random.choice(diagnoses),
        "treatment": random.choice(treatments),
        "department": department,
        "date": treatment_date.strftime("%Y-%m-%d"),
        "treatment_cost": random.randint(500, 25000)
    }

    treatment_records.append(record)


# -----------------------------
# SAVE TO CSV
# -----------------------------

os.makedirs("data", exist_ok=True)


def save_csv(filename, records):

    filepath = os.path.join("data", filename)

    with open(filepath, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )

        writer.writeheader()
        writer.writerows(records)

    print(f"✅ Created {filepath}: {len(records)} records")


save_csv("patients.csv", patients)
save_csv("doctors.csv", doctors)
save_csv("appointments.csv", appointments)
save_csv("treatments.csv", treatment_records)


print("\n🎉 HOSPITAL DATASET GENERATED SUCCESSFULLY!")
print("------------------------------------------")
print(f"👤 Patients      : {len(patients)}")
print(f"👨‍⚕️ Doctors       : {len(doctors)}")
print(f"📅 Appointments  : {len(appointments)}")
print(f"💊 Treatments    : {len(treatment_records)}")