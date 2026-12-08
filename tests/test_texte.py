from app.outils.texte import inverser

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.texte import inverser

client = TestClient(app)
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
    assert response.json() == {"texte": "python", "resultat": "nohtyp"}


def test_route_inverser_vide():
    response = client.get("/inverser/%20")
    assert response.status_code == 400