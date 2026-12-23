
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
    json=auth_data
)

assert auth_response.status_code == 200

token = auth_response.json()["token"]

print("Authentication Successful!")


# STEP 3: Prepare headers
headers = {
    "Cookie": f"token={token}"
}


# STEP 4: Delete booking
delete_response = requests.delete(
    f"{base_url}/booking/{booking_id}",
    headers=headers
)

print("DELETE Status:", delete_response.status_code)
print("DELETE Response:", delete_response.text)

assert delete_response.status_code == 201

print("DELETE Test Passed!")


# STEP 5: Verify booking is deleted
get_response = requests.get(
    f"{base_url}/booking/{booking_id}"
)

print("GET After Delete:", get_response.status_code)

assert get_response.status_code == 404

print("Booking Successfully Deleted!")
print("All DELETE Tests Passed!")
