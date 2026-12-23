
import requests

base_url = "https://restful-booker.herokuapp.com"

response = requests.get(f"{base_url}/booking")

# Validate status code
assert response.status_code == 200

# Convert JSON response
data = response.json()

# Print total bookings
print("Total Bookings:", len(data))

# Print first 5 booking IDs
print("First 5 Booking IDs:")

for booking in data[:5]:
    print(booking["bookingid"])

print("API test passed!")
