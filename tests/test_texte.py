import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.texte import est_palindrome

client = TestClient(app)


def test_radar_est_palindrome():
    assert est_palindrome("radar") is True


def test_a_est_palindrome():
    assert est_palindrome("a") is True


def test_majuscules_ignorees():
    assert est_palindrome("Radar") is True


def test_pas_palindrome():
    assert est_palindrome("bonjour") is False


def test_texte_vide():
    with pytest.raises(ValueError):
        est_palindrome("")


def test_route_est_palindrome():
    response = client.get("/est_palindrome/radar")
    assert response.status_code == 200
    assert response.json() == {"texte": "radar", "est_palindrome": True}


def test_route_est_palindrome_vide():
    response = client.get("/est_palindrome/%20")
    assert response.status_code == 400