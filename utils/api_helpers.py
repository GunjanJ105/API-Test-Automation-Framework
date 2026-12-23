
import requests


def create_booking(base_url, booking_data):

    response = requests.post(
        f"{base_url}/booking",
        json=booking_data,
        timeout=15
    )

    return response


def get_booking(base_url, booking_id):

    response = requests.get(
        f"{base_url}/booking/{booking_id}",
        timeout=15
    )

    return response


def generate_token(base_url):

    auth_data = {
        "username": "admin",
        "password": "password123"
    }

    response = requests.post(
        f"{base_url}/auth",
        json=auth_data,
        timeout=15
    )

    assert response.status_code == 200

    token = response.json().get("token")

    assert token is not None, "Authentication token missing"

    return token


def delete_booking(base_url, booking_id, token):

    headers = {
        "Cookie": f"token={token}"
    }

    response = requests.delete(
        f"{base_url}/booking/{booking_id}",
        headers=headers,
        timeout=15
    )

    return response


def update_booking(base_url, booking_id, booking_data, token):

    headers = {
        "Cookie": f"token={token}",
        "Content-Type": "application/json"
    }

    response = requests.put(
        f"{base_url}/booking/{booking_id}",
        json=booking_data,
        headers=headers,
        timeout=15
    )

    return response


def patch_booking(base_url, booking_id, patch_data, token):

    headers = {
        "Cookie": f"token={token}",
        "Content-Type": "application/json"
    }

    response = requests.patch(
        f"{base_url}/booking/{booking_id}",
        json=patch_data,
        headers=headers,
        timeout=15
    )

    return response
