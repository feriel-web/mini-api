ZERO_ABSOLU = -273.15


def celsius_fahrenheit(c: float) -> float:
    if c < ZERO_ABSOLU:
        raise ValueError("La température ne peut pas être sous le zéro absolu")

    return c * 9 / 5 + 32

def km_miles(km: float) -> float:
    if km < 0:
        raise ValueError("La distance ne peut pas être négative")

    return km * 0.621371