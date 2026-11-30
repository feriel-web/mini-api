from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_route_factorielle():
    response = client.get("/factorielle/5")

    assert response.status_code == 200
    assert response.json() == {"n": 5, "resultat": 120}


def test_route_factorielle_negative():
    response = client.get("/factorielle/-1")

    assert response.status_code == 400
    assert response.json()["detail"] == "n doit être positif ou nul"


def test_route_est_premier():
    response = client.get("/est_premier/7")

    assert response.status_code == 200
    assert response.json() == {"n": 7, "est_premier": True}


def test_route_est_premier_negative():
    response = client.get("/est_premier/-1")

    assert response.status_code == 400
    assert response.json()["detail"] == "n doit être positif ou nul"