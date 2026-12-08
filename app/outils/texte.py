def est_palindrome(texte: str) -> bool:
    if not texte.strip():
        raise ValueError("Le texte ne doit pas être vide")

    texte = texte.lower()
    return texte == texte[::-1]