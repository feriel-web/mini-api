import pytest

from app.outils.math import est_premier, factorielle


def test_factorielle_de_5():
    assert factorielle(5) == 120


def test_factorielle_de_0():
    assert factorielle(0) == 1


def test_factorielle_negative():
    with pytest.raises(ValueError):
        factorielle(-1)


def test_est_premier_7():
    assert est_premier(7) is True


def test_est_premier_0():
    assert est_premier(0) is False


def test_est_premier_1():
    assert est_premier(1) is False


def test_est_premier_negative():
    with pytest.raises(ValueError):
        est_premier(-1)



from app.outils.math import pgcd

def test_pgcd_12_18():
    assert pgcd(12, 18) == 6

def test_pgcd_0_5():
    assert pgcd(0, 5) == 5

def test_pgcd_negatif():
    import pytest
    with pytest.raises(ValueError):
        pgcd(-4, 8)