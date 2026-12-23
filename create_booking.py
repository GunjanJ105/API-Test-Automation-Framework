
import requests

base_url = "https://restful-booker.herokuapp.com"
url = f"{base_url}/booking"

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

response = requests.post(url, json=booking_data)

# Validate status code
assert response.status_code == 200

# Extract response JSON
response_data = response.json()

# Extract booking ID
booking_id = response_data["bookingid"]

# Validate response data
assert response_data["booking"]["firstname"] == "Gunjan"
assert response_data["booking"]["lastname"] == "Jain"
assert response_data["booking"]["totalprice"] == 1500

print("Booking Created Successfully!")
print("Booking ID:", booking_id)
print("All assertions passed!")
