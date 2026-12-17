
import os

# Configure a separate database before importing the application.
os.environ.setdefault(
    "DATABASE_URL",
    "sqlite:///./pytest_test.db"
)

import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.core.database import Base, get_db


# Separate in-memory SQLite database for tests
test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


@pytest.fixture
def client():

    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()

        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


def test_generate_success(client):

    response = client.post(
        "/generate",
        json={
            "prompt": "Explain Python decorators",
            "max_tokens": 500,
            "temperature": 0.7
        }
    )

    assert response.status_code == 200
    assert response.json()["success"] is True


def test_get_generations(client):

    client.post(
        "/generate",
        json={
            "prompt": "Learn FastAPI",
            "max_tokens": 500,
            "temperature": 0.7
        }
    )

    response = client.get("/generations")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_generation_by_id(client):

    create_response = client.post(
        "/generate",
        json={
            "prompt": "Learn SQLAlchemy",
            "max_tokens": 500,
            "temperature": 0.7
        }
    )

    generation_id = create_response.json().get("id")

    response = client.get(
        f"/generations/{generation_id}"
    )

    assert response.status_code == 200
    assert response.json()["prompt"] == "Learn SQLAlchemy"


def test_generation_not_found(client):

    response = client.get("/generations/999")

    assert response.status_code == 404


def test_delete_generation(client):

    client.post(
        "/generate",
        json={
            "prompt": "Learn Docker",
            "max_tokens": 500,
            "temperature": 0.7
        }
    )

    response = client.delete("/generations/1")

    assert response.status_code == 200

    get_response = client.get("/generations")

    assert get_response.status_code == 200
    assert get_response.json() == []


def test_invalid_generation_request(client):

    response = client.post(
        "/generate",
        json={
            "prompt": "",
            "max_tokens": 500,
            "temperature": 0.7
        }
    )

    assert response.status_code == 422
