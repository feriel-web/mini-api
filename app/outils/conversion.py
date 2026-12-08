ZERO_ABSOLU = -273.15


def celsius_fahrenheit(c: float) -> float:
    if c < ZERO_ABSOLU:
        raise ValueError("La température ne peut pas être sous le zéro absolu")

    return c * 9 / 5 + 32
