from models.patient import add_patient

patient = {
    "patient_id": "P1001",
    "name": "Arun Kumar",
    "age": 35,
    "gender": "Male",
    "contact": "9876543210",
    "address": "Chennai",
    "blood_group": "O+"
}

patient_id = add_patient(patient)

print("✅ Patient added successfully!")
print("🆔 MongoDB ID:", patient_id)