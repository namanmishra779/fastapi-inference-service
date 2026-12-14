from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_predict_doubles_input() -> None:
    response = client.get("/predict", params={"x": 21})

    assert response.status_code == 200
    assert response.json() == {"prediction": 42.0}


def test_predict_rejects_non_numeric_input() -> None:
    response = client.get("/predict", params={"x": "not-a-number"})

    assert response.status_code == 422


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
