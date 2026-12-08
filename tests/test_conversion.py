import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.conversion import celsius_fahrenheit, euros_devise, km_miles

client = TestClient(app)


# --- celsius_fahrenheit ---

def test_celsius_fahrenheit_100():
    assert celsius_fahrenheit(100) == 212


def test_celsius_fahrenheit_moins_40():
    assert celsius_fahrenheit(-40) == -40


def test_celsius_fahrenheit_zero_absolu():
    with pytest.raises(ValueError):
        celsius_fahrenheit(-300)


def test_route_celsius_fahrenheit():
    response = client.get("/celsius_fahrenheit/100")
    assert response.status_code == 200
    assert response.json() == {"resultat": 212, "erreur": None, "version": "1.1.0"}


def test_route_celsius_fahrenheit_zero_absolu():
    response = client.get("/celsius_fahrenheit/-300")
    assert response.status_code == 400
    assert response.json()["resultat"] is None


# --- km_miles ---

def test_km_miles_10():
    assert km_miles(10) == pytest.approx(6.21, abs=0.01)


def test_km_miles_0():
    assert km_miles(0) == 0


def test_km_miles_negatif():
    with pytest.raises(ValueError):
        km_miles(-5)


def test_route_km_miles():
    response = client.get("/km_miles/10")
    assert response.status_code == 200
    assert response.json()["resultat"] == pytest.approx(6.21, abs=0.01)


def test_route_km_miles_negatif():
    response = client.get("/km_miles/-5")
    assert response.status_code == 400
    assert response.json()["resultat"] is None


# --- euros_devise ---

def test_euros_devise_100_usd():
    assert euros_devise(100, "USD") == pytest.approx(110)


def test_euros_devise_minuscules():
    assert euros_devise(100, "usd") == pytest.approx(110)


def test_euros_devise_0():
    assert euros_devise(0, "USD") == 0


def test_euros_devise_inconnue():
    with pytest.raises(ValueError):
        euros_devise(100, "XXX")


def test_euros_devise_negatif():
    with pytest.raises(ValueError):
        euros_devise(-10, "USD")


def test_route_euros_devise():
    response = client.get("/euros_devise/100/USD")
    assert response.status_code == 200
    assert response.json()["resultat"] == pytest.approx(110)


def test_route_euros_devise_inconnue():
    response = client.get("/euros_devise/100/XXX")
    assert response.status_code == 400
    assert response.json() == {
        "resultat": None,
        "erreur": "Devise inconnue : XXX",
        "version": "1.1.0",
    }