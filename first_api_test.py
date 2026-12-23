
import requests

# Base URL of the API
base_url = "https://restful-booker.herokuapp.com"

# Endpoint
endpoint = "/booking"

# Complete URL
url = base_url + endpoint

# Send GET request
response = requests.get(url)

# Print response details
print("Status Code:", response.status_code)

print("Response Body:")
print(response.json())

print("Response Time:", response.elapsed.total_seconds(), "seconds")
