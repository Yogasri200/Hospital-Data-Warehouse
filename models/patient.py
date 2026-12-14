from database.mongodb import patients_collection


def add_patient(patient_data):
    result = patients_collection.insert_one(patient_data)
    return result.inserted_id


def get_all_patients():
    return list(patients_collection.find({}, {"_id": 0}))


def get_patient(patient_id):
    return patients_collection.find_one(
        {"patient_id": patient_id},
        {"_id": 0}
    )


def update_patient(patient_id, updated_data):
    result = patients_collection.update_one(
        {"patient_id": patient_id},
        {"$set": updated_data}
    )
    return result.modified_count


def delete_patient(patient_id):
    result = patients_collection.delete_one(
        {"patient_id": patient_id}
    )
    return result.deleted_count