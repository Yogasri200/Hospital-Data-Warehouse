from database.mongodb import doctors_collection


def add_doctor(doctor_data):
    result = doctors_collection.insert_one(doctor_data)
    return result.inserted_id


def get_all_doctors():
    return list(doctors_collection.find({}, {"_id": 0}))


def get_doctor(doctor_id):
    return doctors_collection.find_one(
        {"doctor_id": doctor_id},
        {"_id": 0}
    )


def update_doctor(doctor_id, updated_data):
    result = doctors_collection.update_one(
        {"doctor_id": doctor_id},
        {"$set": updated_data}
    )
    return result.modified_count


def delete_doctor(doctor_id):
    result = doctors_collection.delete_one(
        {"doctor_id": doctor_id}
    )
    return result.deleted_count