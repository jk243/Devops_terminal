
import pytest
from app import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr("app.DATA_DIR", tmp_path)
    monkeypatch.setattr(
        "app.DATA_FILE", tmp_path / "submissions.json"
    )

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 999
  

def test_submit(client):
    response = client.post(
        "/submit",
        json={
            "student": "Hamza",
            "assignment": "DevOps Lab"
        }
    )

    assert response.status_code == 201


def test_get_submissions(client):
    client.post(
        "/submit",
        json={
            "student": "Hamza",
            "assignment": "DevOps Lab"
        }
    )

    response = client.get("/submissions")

    assert response.status_code == 200
    assert len(response.get_json()) == 1
