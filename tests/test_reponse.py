from fastapi.testclient import TestClient

from app.main import app
from app.reponse import VERSION, reponse

client = TestClient(app)


def test_reponse_succes():
    assert reponse(5) == {"resultat": 5, "erreur": None, "version": VERSION}


def test_reponse_erreur():
    assert reponse(erreur="oups") == {"resultat": None, "erreur": "oups", "version": VERSION}


def test_version():
    assert VERSION == "1.1.0"


def test_route_inconnue():
    response = client.get("/nexiste_pas")
    assert response.status_code == 404
    assert response.json()["resultat"] is None
    assert response.json()["erreur"] is not None


def test_parametre_invalide():
    response = client.get("/factorielle/abc")
    assert response.status_code == 422
    assert response.json() == {"resultat": None, "erreur": "Paramètre invalide", "version": VERSION}