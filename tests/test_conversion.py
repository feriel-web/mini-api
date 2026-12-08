import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.conversion import celsius_fahrenheit

client = TestClient(app)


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
    assert response.json() == {"celsius": 100, "fahrenheit": 212}


def test_route_celsius_fahrenheit_zero_absolu():
    response = client.get("/celsius_fahrenheit/-300")
    assert response.status_code == 400