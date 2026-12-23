
import requests

base_url = "https://restful-booker.herokuapp.com"

# Step 1: Create booking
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
    json=booking_data,
    timeout=15
)

print("POST Status:", post_response.status_code)

assert post_response.status_code == 200

# Step 2: Extract booking ID
booking_id = post_response.json()["bookingid"]

print("New Booking ID:", booking_id)

# Step 3: Retrieve the same booking
get_response = requests.get(
    f"{base_url}/booking/{booking_id}",
    timeout=15
)

print("GET Status:", get_response.status_code)

assert get_response.status_code == 200

# Step 4: Validate booking details
retrieved_data = get_response.json()

assert retrieved_data["firstname"] == "Gunjan"
assert retrieved_data["lastname"] == "Jain"
assert retrieved_data["totalprice"] == 1500

print("Booking retrieved successfully!")
print("All tests passed!")
