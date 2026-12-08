def est_palindrome(texte: str) -> bool:
    if not texte.strip():
        raise ValueError("Le texte ne doit pas être vide")

    texte = texte.lower()
    return texte == texte[::-1]


def inverser(texte: str) -> str:
    if not texte.strip():
        raise ValueError("Le texte ne doit pas être vide")

    return texte[::-1]


def compter_voyelles(texte: str) -> int:
    if not texte.strip():
        raise ValueError("Le texte ne doit pas être vide")

    return sum(1 for lettre in texte.lower() if lettre in "aeiou")
