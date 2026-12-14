from models.doctor import add_doctor

doctor = {
    "doctor_id": "D1001",
    "name": "Dr. Priya Sharma",
    "specialization": "Cardiology",
    "contact": "9876543211",
    "department": "Cardiology",
    "experience_years": 8
}

doctor_id = add_doctor(doctor)

print("✅ Doctor added successfully!")
print("🆔 MongoDB ID:", doctor_id)