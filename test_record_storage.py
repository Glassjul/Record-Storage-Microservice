# Test program for the Record Storage Microservice.
# This is a separate program: it only talks to the microservice
# by sending HTTP requests, the same way the main program will.

import time

import requests

BASE_URL = "http://127.0.0.1:5101"

print("Test 1: Save a complete record")
new_record = {
    "name": "Test Adopter",
    "email": "test@example.com",
    "dog_name": "Bella",
    "request_type": "adopt",
}
response = requests.post(BASE_URL + "/records", json=new_record)
print("  Status code:", response.status_code)
print("  Response:", response.json())
saved_id = response.json()["id"]
print()

print("Test 2: Save a record that is missing email and request_type")
incomplete_record = {
    "name": "Test Adopter",
    "dog_name": "Bella",
}
response = requests.post(BASE_URL + "/records", json=incomplete_record)
print("  Status code:", response.status_code)
print("  Response:", response.json())
print()

print("Test 3: Look up the record saved in Test 1")
start_time = time.time()
response = requests.get(BASE_URL + "/records/" + saved_id)
end_time = time.time()
print("  Status code:", response.status_code)
print("  Response:", response.json())
if response.json()["record"] == new_record:
    print("  Every field matches what was saved: PASS")
else:
    print("  Fields do not match: FAIL")
elapsed_seconds = end_time - start_time
print("  Time:", round(elapsed_seconds, 3), "seconds")
if elapsed_seconds < 1:
    print("  Under 1 second: PASS")
else:
    print("  Under 1 second: FAIL")
print()

print("Test 4: Look up an ID that does not exist")
response = requests.get(BASE_URL + "/records/REQ-9999")
print("  Status code:", response.status_code)
print("  Response:", response.json())