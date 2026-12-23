
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_invalid_booking_id():

    invalid_id = "invalid-booking-id"

    response = requests.get(
        f"{BASE_URL}/booking/{invalid_id}",
        timeout=15
    )

    print("Status Code:", response.status_code)

    # Verify invalid booking is not found
    assert response.status_code == 404

    print("Invalid Booking ID Test Passed!")

def test_invalid_authentication():

    auth_data = {
        "username": "admin",
        "password": "wrongpassword"
    }

    response = requests.post(
        f"{BASE_URL}/auth",
        json=auth_data,
        timeout=15
    )

    print("Authentication Response:", response.json())

    # Restful-Booker returns HTTP 200
    # even when credentials are rejected.
    assert response.status_code == 200

    response_data = response.json()

    assert "token" not in response_data

    assert response_data["reason"] == "Bad credentials"

    print("Invalid Authentication Test Passed!")

def test_update_without_authentication():

    booking_data = {
        "firstname": "Test",
        "lastname": "User",
        "totalprice": 1000,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-25",
            "checkout": "2026-12-28"
        },
        "additionalneeds": "Breakfast"
    }

    # Use a newly created booking
    create_response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=15
    )

    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    # Attempt PUT without authentication
    update_response = requests.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=booking_data,
        timeout=15
    )

    print("Unauthenticated PUT Status:",
          update_response.status_code)

    assert update_response.status_code == 403

    print("Missing Authentication Test Passed!")

    # Cleanup using valid authentication
    auth_response = requests.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        },
        timeout=15
    )

    assert auth_response.status_code == 200

    token = auth_response.json()["token"]

    requests.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers={"Cookie": f"token={token}"},
        timeout=15
    )
