from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
def test_route_est_premier():
    response = client.get("/est_premier/7")

    assert response.status_code == 200
    assert response.json() == {"n": 7, "est_premier": True}


def test_route_est_premier_negative():
    response = client.get("/est_premier/-1")

    assert response.status_code == 400
