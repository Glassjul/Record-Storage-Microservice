# Record Storage Microservice

Saves records and returns them by ID. Records are kept in `records.json`, so they are still available after the service restarts.

## List all records

**Request:** `GET /records`

**Response (200):**

```json
{"status": "found", "records": [{"id": "REQ-0001", "name": "Jane Doe", "email": "jane@example.com", "dog_name": "Bella", "request_type": "adopt"}]}
```

## How to run

```
pip install -r requirements.txt
python3 app.py
```

The service runs at `http://127.0.0.1:5101`.

## Save a record

**Request:** `POST /records` with a JSON body. Required fields: `name`, `email`, `dog_name`, `request_type`. Other fields are saved too.

```json
{"name": "Jane Doe", "email": "jane@example.com", "dog_name": "Bella", "request_type": "adopt"}
```

**Response (201):**

```json
{"status": "saved", "id": "REQ-0001"}
```

**Response if fields are missing (400):**

```json
{"status": "error", "message": "Missing required field(s): email", "missing_fields": ["email"]}
```

## Get a record

**Request:** `GET /records/<id>`, for example `GET /records/REQ-0001`

**Response (200):**

```json
{"status": "found", "id": "REQ-0001", "record": {"name": "Jane Doe", "email": "jane@example.com", "dog_name": "Bella", "request_type": "adopt"}}
```

**Response if the ID does not exist (404):**

```json
{"status": "error", "message": "record not found"}
```

## Example call (Python)

```python
import requests

response = requests.post("http://127.0.0.1:5101/records", json={"name": "Jane Doe", "email": "jane@example.com", "dog_name": "Bella", "request_type": "adopt"})
print(response.json())
```