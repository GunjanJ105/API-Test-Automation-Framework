
import requests

base_url = "https://restful-booker.herokuapp.com"

# STEP 1: Create a booking
booking_data = {
    "firstname": "Gunjan",
    "lastname": "Jain",
    "totalprice": 1500,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2026-12-25",
        "checkout": "2026-12-28"
    },
    "additionalneeds": "Breakfast"
}

post_response = requests.post(
    f"{base_url}/booking",
    json=booking_data
)

assert post_response.status_code == 200

booking_id = post_response.json()["bookingid"]

print("Booking Created:", booking_id)



# STEP 2: Generate authentication token

auth_data = {
    "username": "admin",
    "password": "password123"
}

auth_response = requests.post(
    f"{base_url}/auth",
    json=auth_data,
    timeout=15
)

print("Authentication Status:", auth_response.status_code)
print("Authentication Response:", auth_response.text)

# Validate authentication response
assert auth_response.status_code == 200, "Authentication request failed!"

auth_result = auth_response.json()

assert "token" in auth_result, (
    f"Token missing from response: {auth_result}"
)

token = auth_result["token"]

print("Authentication Successful!")



# STEP 3: Prepare authentication headers
headers = {
    "Cookie": f"token={token}",
    "Content-Type": "application/json"
}


# STEP 4: Update complete booking using PUT
updated_booking = {
    "firstname": "Gunjan",
    "lastname": "Sharma",
    "totalprice": 2000,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2026-12-25",
        "checkout": "2026-12-28"
    },
    "additionalneeds": "Lunch"
}

put_response = requests.put(
    f"{base_url}/booking/{booking_id}",
    json=updated_booking,
    headers=headers
)

print("PUT Status:", put_response.status_code)

assert put_response.status_code == 200

put_data = put_response.json()

assert put_data["lastname"] == "Sharma"
assert put_data["totalprice"] == 2000

print("PUT Test Passed!")
print("Updated Booking:", put_data)


# STEP 5: Update booking using PATCH

patch_data = {
    "lastname": "Verma"
}

patch_response = requests.patch(
    f"{base_url}/booking/{booking_id}",
    json=patch_data,
    headers=headers
)

print("PATCH Status:", patch_response.status_code)

# Validate status code
assert patch_response.status_code == 200

patch_result = patch_response.json()

# Validate updated field
assert patch_result["lastname"] == "Verma"

# Validate unchanged fields
assert patch_result["firstname"] == "Gunjan"
assert patch_result["totalprice"] == 2000

print("PATCH Test Passed!")
print("Final Booking:", patch_result)
