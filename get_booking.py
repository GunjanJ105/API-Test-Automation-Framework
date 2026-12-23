import requests

base_url = "https://restful-booker.herokuapp.com"

booking_id = 1067

url = f"{base_url}/booking/{booking_id}"

response = requests.get(url)

print("Status Code:", response.status_code)

if response.status_code == 200:
    booking_data = response.json()

    print("Booking Details:")
    print(booking_data)

else:
    print("Booking not found!")