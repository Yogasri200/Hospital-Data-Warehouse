import pandas as pd

from extract import extract_data

def transform_data():

    # Extract the raw data
    patients, doctors, appointments, treatments = extract_data()

    # -----------------------------
    # CLEAN PATIENT DATA
    # -----------------------------

    patients = patients.drop_duplicates(
        subset=["patient_id"]
    )

    patients["name"] = patients["name"].str.strip()
    patients["gender"] = patients["gender"].str.strip()
    patients["blood_group"] = patients["blood_group"].str.strip()

    patients["age"] = pd.to_numeric(
        patients["age"],
        errors="coerce"
    )

    # -----------------------------
    # CLEAN DOCTOR DATA
    # -----------------------------

    doctors = doctors.drop_duplicates(
        subset=["doctor_id"]
    )

    doctors["name"] = doctors["name"].str.strip()
    doctors["department"] = doctors["department"].str.strip()
    doctors["specialization"] = doctors["specialization"].str.strip()

    doctors["experience_years"] = pd.to_numeric(
        doctors["experience_years"],
        errors="coerce"
    )

    # -----------------------------
    # CLEAN APPOINTMENT DATA
    # -----------------------------

    appointments = appointments.drop_duplicates(
        subset=["appointment_id"]
    )

    appointments["date"] = pd.to_datetime(
        appointments["date"],
        errors="coerce"
    )

    appointments["status"] = appointments["status"].str.strip()

    # -----------------------------
    # CLEAN TREATMENT DATA
    # -----------------------------

    treatments = treatments.drop_duplicates(
        subset=["record_id"]
    )

    treatments["date"] = pd.to_datetime(
        treatments["date"],
        errors="coerce"
    )

    treatments["treatment_cost"] = pd.to_numeric(
        treatments["treatment_cost"],
        errors="coerce"
    )

    treatments["department"] = treatments["department"].str.strip()

    print("\n✅ Data transformation completed!")

    print("\n📊 Transformed Data:")
    print(f"👤 Patients      : {len(patients)}")
    print(f"👨‍⚕️ Doctors       : {len(doctors)}")
    print(f"📅 Appointments  : {len(appointments)}")
    print(f"💊 Treatments    : {len(treatments)}")

    return patients, doctors, appointments, treatments


if __name__ == "__main__":
    transform_data()