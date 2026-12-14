import pandas as pd
import os


DATA_PATH = "data"


def extract_data():

    patients = pd.read_csv(
        os.path.join(DATA_PATH, "patients.csv")
    )

    doctors = pd.read_csv(
        os.path.join(DATA_PATH, "doctors.csv")
    )

    appointments = pd.read_csv(
        os.path.join(DATA_PATH, "appointments.csv")
    )

    treatments = pd.read_csv(
        os.path.join(DATA_PATH, "treatments.csv")
    )

    print("✅ Data extracted successfully!")

    print(f"👤 Patients      : {len(patients)}")
    print(f"👨‍⚕️ Doctors       : {len(doctors)}")
    print(f"📅 Appointments  : {len(appointments)}")
    print(f"💊 Treatments    : {len(treatments)}")

    return patients, doctors, appointments, treatments


if __name__ == "__main__":
    extract_data()