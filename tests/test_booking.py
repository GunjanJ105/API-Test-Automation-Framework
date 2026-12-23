
from utils.api_helpers import get_booking


def test_get_booking_ids(base_url):

    import requests

    response = requests.get(
        f"{base_url}/booking",
        timeout=15
    )

    assert response.status_code == 200

    booking_data = response.json()

    assert isinstance(booking_data, list)

    print("Booking IDs retrieved successfully!")


def test_create_and_get_booking(
    base_url,
    booking_id,
    booking_data
):

    response = get_booking(base_url, booking_id)

    assert response.status_code == 200

    actual_data = response.json()

    assert actual_data["firstname"] == booking_data["firstname"]

    assert actual_data["lastname"] == booking_data["lastname"]

    assert actual_data["totalprice"] == booking_data["totalprice"]

    print("Booking created and retrieved successfully!")
