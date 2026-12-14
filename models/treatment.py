from database.mongodb import treatments_collection


def add_treatment(treatment_data):
    result = treatments_collection.insert_one(treatment_data)
    return result.inserted_id


def get_all_treatments():
    return list(treatments_collection.find({}, {"_id": 0}))


def get_treatment(record_id):
    return treatments_collection.find_one(
        {"record_id": record_id},
        {"_id": 0}
    )


def update_treatment(record_id, updated_data):
    result = treatments_collection.update_one(
        {"record_id": record_id},
        {"$set": updated_data}
    )
    return result.modified_count


def delete_treatment(record_id):
    result = treatments_collection.delete_one(
        {"record_id": record_id}
    )
    return result.deleted_count