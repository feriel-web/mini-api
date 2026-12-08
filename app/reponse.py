# Version de l'API, renvoyée dans chaque réponse.
VERSION = "1.1.0"


# Construit le format de réponse commun à toutes les routes.
def reponse(resultat=None, erreur=None) -> dict:
    return {"resultat": resultat, "erreur": erreur, "version": VERSION}