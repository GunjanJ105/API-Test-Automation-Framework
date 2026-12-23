
import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.mark.parametrize(
    "firstname, lastname, price",
    [
        ("Gunjan", "Jain", 1500),
        ("Rahul", "Sharma", 2000),
        ("Priya", "Verma", 2500),
        ("Aman", "Kumar", 3000)
    ]
)
def test_create_booking_with_multiple_data(
    firstname,
    lastname,
    price
):

    booking_data = {
        "firstname": firstname,
        "lastname": lastname,
        "totalprice": price,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-25",
            "checkout": "2026-12-28"
        },
        "additionalneeds": "Breakfast"
    }

    response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=15
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["booking"]["firstname"] == firstname
    assert response_data["booking"]["lastname"] == lastname
    assert response_data["booking"]["totalprice"] == price

    print(f"Booking created for {firstname}")
