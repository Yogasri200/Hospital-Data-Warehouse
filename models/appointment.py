from database.mongodb import appointments_collection


def add_appointment(appointment_data):
    result = appointments_collection.insert_one(appointment_data)
    return result.inserted_id


def get_all_appointments():
    return list(appointments_collection.find({}, {"_id": 0}))


def get_appointment(appointment_id):
    return appointments_collection.find_one(
        {"appointment_id": appointment_id},
        {"_id": 0}
    )


def update_appointment(appointment_id, updated_data):
    result = appointments_collection.update_one(
        {"appointment_id": appointment_id},
        {"$set": updated_data}
    )
    return result.modified_count


def delete_appointment(appointment_id):
    result = appointments_collection.delete_one(
        {"appointment_id": appointment_id}
    )
    return result.deleted_count