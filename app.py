# Record Storage Microservice
# Saves records to a JSON file and returns them by ID.
# Runs on port 5101 and accepts HTTP requests from other programs.

import json
import os

from flask import Flask, request, jsonify

app = Flask(__name__)

# Records are kept in a file so they are still there after a restart.
RECORDS_FILE = "records.json"

REQUIRED_FIELDS = ["name", "email", "dog_name", "request_type"]


def load_records():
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
    return "REQ-" + str(next_number).zfill(4)


def find_missing_fields(record):
    """Return the names of required fields that are missing or empty."""
    missing_fields = []
    for field in REQUIRED_FIELDS:
        if field not in record or str(record[field]).strip() == "":
            missing_fields.append(field)
    return missing_fields


def add_record(record):
    """Save a record under a new ID and return the ID."""
    records = load_records()
    new_id = make_new_id(records)
    records[new_id] = record
    save_records(records)
    return new_id


@app.route("/records", methods=["POST"])
def create_record():
    new_record = request.get_json()
    if new_record is None:
        return jsonify({"status": "error", "message": "Request body must be JSON"}), 400

    missing_fields = find_missing_fields(new_record)
    if len(missing_fields) > 0:
        message = "Missing required field(s): " + ", ".join(missing_fields)
        error = {"status": "error", "message": message, "missing_fields": missing_fields}
        return jsonify(error), 400

    new_id = add_record(new_record)
    return jsonify({"status": "saved", "id": new_id}), 201


@app.route("/records/<record_id>", methods=["GET"])
def get_record(record_id):
    records = load_records()
    if record_id not in records:
        return jsonify({"status": "error", "message": "record not found"}), 404
    return jsonify({"status": "found", "id": record_id, "record": records[record_id]}), 200


if __name__ == "__main__":
    app.run(port=5101, debug=True)
