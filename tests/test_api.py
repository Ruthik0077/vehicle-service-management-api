from datetime import date, timedelta


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_register_login_and_create_vehicle(client, auth_headers):
    vehicle = {
        "registration_number": "TS28AB1234",
        "manufacturer": "Renault",
        "model": "Kiger",
        "year": 2025,
        "vin": "MA1ABCDEFGHIJKLMN",
    }
    response = client.post("/api/v1/vehicles", json=vehicle, headers=auth_headers)
    assert response.status_code == 201
    assert response.json()["registration_number"] == "TS28AB1234"

    response = client.get("/api/v1/vehicles", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_customer_service_booking_workflow(client, auth_headers):
    vehicle_response = client.post("/api/v1/vehicles", json={
        "registration_number": "TS28CD5678",
        "manufacturer": "Renault",
        "model": "Triber",
        "year": 2024,
    }, headers=auth_headers)
    vehicle_id = vehicle_response.json()["id"]

    response = client.post("/api/v1/bookings", json={
        "vehicle_id": vehicle_id,
        "service_type": "general",
        "preferred_date": str(date.today() + timedelta(days=7)),
        "description": "Periodic service and engine oil replacement",
        "service_center": "Renault Service Centre, Chennai",
    }, headers=auth_headers)
    assert response.status_code == 201
    booking_id = response.json()["id"]
    assert response.json()["status"] == "requested"

    response = client.patch(f"/api/v1/bookings/{booking_id}/cancel", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["status"] == "cancelled"


def test_unauthenticated_vehicle_access_is_rejected(client):
    response = client.get("/api/v1/vehicles")
    assert response.status_code == 401
