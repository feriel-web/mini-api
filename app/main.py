from fastapi import FastAPI

from app.erreurs import enregistrer_erreurs
from app.outils.conversion import celsius_fahrenheit, euros_devise, km_miles
from app.outils.math import est_premier, factorielle, pgcd
from app.outils.texte import compter_voyelles, est_palindrome, inverser
from app.reponse import VERSION, reponse

app = FastAPI(title="Mini API", version=VERSION)

# Toutes les erreurs sont gérées à un seul endroit : app/erreurs.py
enregistrer_erreurs(app)


# Route de santé : permet de vérifier que l'API est bien en marche.
@app.get("/sante")
def sante():
    return reponse("ok")


# --- Module math ---

@app.get("/factorielle/{n}")
def route_factorielle(n: int):
    return reponse(factorielle(n))


@app.get("/est_premier/{n}")
def route_est_premier(n: int):
    return reponse(est_premier(n))


@app.get("/pgcd/{a}/{b}")
def route_pgcd(a: int, b: int):
    return reponse(pgcd(a, b))


# --- Module texte ---

@app.get("/est_palindrome/{texte}")
def route_est_palindrome(texte: str):
    return reponse(est_palindrome(texte))


@app.get("/inverser/{texte}")
def route_inverser(texte: str):
    return reponse(inverser(texte))


@app.get("/compter_voyelles/{texte}")
def route_compter_voyelles(texte: str):
    return reponse(compter_voyelles(texte))


# --- Module conversion ---

@app.get("/celsius_fahrenheit/{c}")
def route_celsius_fahrenheit(c: float):
    return reponse(celsius_fahrenheit(c))


@app.get("/km_miles/{km}")
def route_km_miles(km: float):
    return reponse(km_miles(km))


@app.get("/euros_devise/{montant}/{devise}")
def route_euros_devise(montant: float, devise: str):
    return reponse(euros_devise(montant, devise))