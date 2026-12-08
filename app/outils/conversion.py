ZERO_ABSOLU = -273.15

# Taux de change fixes : 1 euro = X devise (valeurs d'exemple).
TAUX_DE_CHANGE = {
    "USD": 1.10,
    "GBP": 0.85,
    "DZD": 150.0,
}


def celsius_fahrenheit(c: float) -> float:
    if c < ZERO_ABSOLU:
        raise ValueError("La température ne peut pas être sous le zéro absolu")

    return c * 9 / 5 + 32


def km_miles(km: float) -> float:
    if km < 0:
        raise ValueError("La distance ne peut pas être négative")

    return km * 0.621371


def euros_devise(montant: float, devise: str) -> float:
    if montant < 0:
        raise ValueError("Le montant ne peut pas être négatif")

    devise = devise.upper()
    if devise not in TAUX_DE_CHANGE:
        raise ValueError(f"Devise inconnue : {devise}")

    return montant * TAUX_DE_CHANGE[devise]
