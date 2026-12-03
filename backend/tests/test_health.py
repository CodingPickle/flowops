from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

# This test checks that the health check endpoint returns a 200 status code and the expected JSON response.