import os

os.environ["DATABASE_URL"] = "sqlite:///./test_vehicle_service.db"
os.environ["SECRET_KEY"] = "test-secret-key-at-least-32-bytes-long"

import pytest
from fastapi.testclient import TestClient

from app.core.database import Base, engine
from app.main import app


@pytest.fixture(autouse=True)
def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def auth_headers(client):
    client.post("/api/v1/auth/register", json={
        "full_name": "Ruthik Dommeti",
        "email": "ruthik@example.com",
        "password": "strongpass123",
    })
    response = client.post("/api/v1/auth/login", json={
        "email": "ruthik@example.com",
        "password": "strongpass123",
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
