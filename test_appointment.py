from models.appointment import add_appointment

appointment = {
    "appointment_id": "A1001",
    "patient_id": "P1001",
    "doctor_id": "D1001",
    "date": "2026-08-31",
    "time": "10:30",
    "status": "Scheduled",
    "reason": "Regular consultation"
}

appointment_id = add_appointment(appointment)

print("✅ Appointment added successfully!")
print("🆔 MongoDB ID:", appointment_id)