def inverser(texte: str) -> str:
    if not texte.strip():
        raise ValueError("Le texte ne doit pas être vide")

    return texte[::-1]