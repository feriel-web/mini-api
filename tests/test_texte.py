import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.texte import compter_voyelles, est_palindrome, inverser

client = TestClient(app)


# --- est_palindrome ---

def test_radar_est_palindrome():
    assert est_palindrome("radar") is True


def test_a_est_palindrome():
    assert est_palindrome("a") is True


def test_majuscules_ignorees():
    assert est_palindrome("Radar") is True


def test_pas_palindrome():
    assert est_palindrome("bonjour") is False


def test_palindrome_vide():
    with pytest.raises(ValueError):
        est_palindrome("")


def test_route_est_palindrome():
    response = client.get("/est_palindrome/radar")
    assert response.status_code == 200
    assert response.json() == {"resultat": True, "erreur": None, "version": "1.1.0"}


def test_route_est_palindrome_vide():
    response = client.get("/est_palindrome/%20")
    assert response.status_code == 400
    assert response.json()["resultat"] is None
    assert response.json()["erreur"] == "Le texte ne doit pas être vide"


# --- inverser ---

def test_inverser_python():
    assert inverser("python") == "nohtyp"


def test_inverser_a():
    assert inverser("a") == "a"


def test_inverser_vide():
    with pytest.raises(ValueError):
        inverser("")


def test_route_inverser():
    response = client.get("/inverser/python")
    assert response.status_code == 200
    assert response.json() == {"resultat": "nohtyp", "erreur": None, "version": "1.1.0"}


def test_route_inverser_vide():
    response = client.get("/inverser/%20")
    assert response.status_code == 400
    assert response.json()["resultat"] is None


# --- compter_voyelles ---

def test_compter_voyelles_bonjour():
    assert compter_voyelles("bonjour") == 3


def test_compter_voyelles_xyz():
    assert compter_voyelles("xyz") == 0


def test_compter_voyelles_majuscules():
    assert compter_voyelles("BONJOUR") == 3


def test_compter_voyelles_vide():
    with pytest.raises(ValueError):
        compter_voyelles("")


def test_route_compter_voyelles():
    response = client.get("/compter_voyelles/bonjour")
    assert response.status_code == 200
    assert response.json() == {"resultat": 3, "erreur": None, "version": "1.1.0"}


def test_route_compter_voyelles_vide():
    response = client.get("/compter_voyelles/%20")
    assert response.status_code == 400
    assert response.json()["resultat"] is None