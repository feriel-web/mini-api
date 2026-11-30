
import pytest

from app.outils.math import est_premier


def test_est_premier_7():
    assert est_premier(7) is True


def test_est_premier_0():
    assert est_premier(0) is False


def test_est_premier_1():
    assert est_premier(1) is False


def test_est_premier_negative():
    with pytest.raises(ValueError):
        est_premier(-1)
