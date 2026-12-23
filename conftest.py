
import pytest

from utils.api_helpers import (
    create_booking,
    generate_token,
    delete_booking
)


@pytest.fixture
def base_url():
    return "https://restful-booker.herokuapp.com"


@pytest.fixture
def booking_data():
    return {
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


@pytest.fixture
def auth_token(base_url):
    return generate_token(base_url)


@pytest.fixture
def booking_id(base_url, booking_data, auth_token):

    response = create_booking(base_url, booking_data)

    assert response.status_code == 200

    booking_id = response.json()["bookingid"]

    print("Created Booking:", booking_id)

    yield booking_id

    # Cleanup after test
    delete_response = delete_booking(
        base_url,
        booking_id,
        auth_token
    )

    assert delete_response.status_code == 201
