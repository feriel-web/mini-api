from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_route_factorielle():
    response = client.get("/factorielle/5")
    assert response.status_code == 200
    assert response.json() == {"resultat": 120, "erreur": None, "version": "1.1.0"}


def test_route_factorielle_negative():
    response = client.get("/factorielle/-1")
    assert response.status_code == 400
    assert response.json() == {
        "resultat": None,
        "erreur": "n doit être positif ou nul",
        "version": "1.1.0",
    }


def test_route_est_premier():
    response = client.get("/est_premier/7")
    assert response.status_code == 200
    assert response.json()["resultat"] is True


def test_route_est_premier_negative():
    response = client.get("/est_premier/-1")
    assert response.status_code == 400
    assert response.json()["erreur"] == "n doit être positif ou nul"


def test_route_pgcd():
    response = client.get("/pgcd/12/18")
    assert response.status_code == 200
    assert response.json()["resultat"] == 6


def test_route_pgcd_negatif():
    response = client.get("/pgcd/-4/8")
    assert response.status_code == 400
    assert response.json()["resultat"] is None