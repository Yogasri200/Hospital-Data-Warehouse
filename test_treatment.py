from models.treatment import add_treatment

treatment = {
    "record_id": "R1001",
    "patient_id": "P1001",
    "doctor_id": "D1001",
    "diagnosis": "Hypertension",
    "treatment": "Blood pressure medication and lifestyle monitoring",
    "department": "Cardiology",
    "date": "2026-08-31",
    "treatment_cost": 1500
}

record_id = add_treatment(treatment)

print("✅ Treatment record added successfully!")
print("🆔 MongoDB ID:", record_id)