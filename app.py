# Record Storage Microservice
# Saves records to a JSON file and returns them by ID.
# Runs on its own port (5101) so other programs can send it HTTP requests.

import json
import os

from flask import Flask, request, jsonify

app = Flask(__name__)

# The file where all records are kept.
# Using a file (not just a Python list) means records are still there
# after the microservice is stopped and started again.
RECORDS_FILE = "records.json"

# Fields every record must have
REQUIRED_FIELDS = ["name", "email", "dog_name", "request_type"]


def load_records():
    # If the file does not exist yet, there are no records
    if not os.path.exists(RECORDS_FILE):
        return {}

    with open(RECORDS_FILE, "r") as file:
        records = json.load(file)
    return records


def save_records(records):
    with open(RECORDS_FILE, "w") as file:
        json.dump(records, file, indent=2)


def make_new_id(records):
    # IDs look like REQ-0001, REQ-0002, and so on
    next_number = len(records) + 1
    new_id = "REQ-" + str(next_number).zfill(4)
    return new_id


# Save a record
# The main program sends a POST request with the record as JSON
@app.route("/records", methods=["POST"])
def create_record():
    new_record = request.get_json()

    # The request must contain a JSON object
    if new_record is None:
        return jsonify({"status": "error", "message": "Request body must be JSON"}), 400

    # Find any required fields that are missing or empty
    missing_fields = []
    for field in REQUIRED_FIELDS:
        if field not in new_record or str(new_record[field]).strip() == "":
            missing_fields.append(field)

    # If any are missing, do not save, and say which ones
    if len(missing_fields) > 0:
        message = "Missing required field(s): " + ", ".join(missing_fields)
        return jsonify({"status": "error", "message": message, "missing_fields": missing_fields}), 400

    # Save the record under a new ID
    records = load_records()
    new_id = make_new_id(records)
    records[new_id] = new_record
    save_records(records)

    return jsonify({"status": "saved", "id": new_id}), 201

@app.route("/records", methods=["GET"])
def list_records():
    """Return every saved record, each with its ID."""
    records = load_records()
    record_list = []
    for record_id in records:
        record_with_id = {"id": record_id}
        record_with_id.update(records[record_id])
        record_list.append(record_with_id)
    return jsonify({"status": "found", "records": record_list}), 200

# Look up a record by its ID
# The main program sends a GET request, for example /records/REQ-0001
@app.route("/records/<record_id>", methods=["GET"])
def get_record(record_id):
    records = load_records()

    if record_id not in records:
        return jsonify({"status": "error", "message": "record not found"}), 404

    return jsonify({"status": "found", "id": record_id, "record": records[record_id]}), 200


if __name__ == "__main__":
    app.run(port=5101, debug=True)