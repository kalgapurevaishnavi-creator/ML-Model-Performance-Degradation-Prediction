from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_status_endpoint():
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    assert response.json() == {"status": "API is running"}


def test_degradation_prediction_endpoint():
    response = client.get("/api/v1/degradation/predict")
    assert response.status_code == 200

    data = response.json()
    assert "predicted_class" in data
    assert data["predicted_class"] in [0, 1]
    assert "warning" in data