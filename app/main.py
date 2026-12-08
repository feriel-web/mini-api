
from fastapi import FastAPI

from app.erreurs import enregistrer_erreurs
from app.outils.conversion import celsius_fahrenheit, euros_devise, km_miles
from app.outils.math import est_premier, factorielle, pgcd
from app.outils.texte import compter_voyelles, est_palindrome, inverser

app = FastAPI(title="Mini API")

# Les ValueError sont transformées en erreur 400 à un seul endroit : app/erreurs.py
enregistrer_erreurs(app)


# Route de santé : permet de vérifier que l'API est bien en marche.
@app.get("/sante")
def sante():
    return {"statut": "ok"}


# Route factorielle : calcule la factorielle d'un nombre.
@app.get("/factorielle/{n}")
def route_factorielle(n: int):
    return {"n": n, "resultat": factorielle(n)}


# Route est_premier : vérifie si un nombre est premier.
@app.get("/est_premier/{n}")
def route_est_premier(n: int):
    return {"n": n, "est_premier": est_premier(n)}


# Route pgcd : calcule le plus grand diviseur commun de deux nombres.
@app.get("/pgcd/{a}/{b}")
def route_pgcd(a: int, b: int):
    return {"a": a, "b": b, "pgcd": pgcd(a, b)}


# Route est_palindrome : vérifie si un texte se lit pareil dans les deux sens.
@app.get("/est_palindrome/{texte}")
def route_est_palindrome(texte: str):
    return {"texte": texte, "est_palindrome": est_palindrome(texte)}


# Route inverser : renvoie le texte écrit à l'envers.
@app.get("/inverser/{texte}")
def route_inverser(texte: str):
    return {"texte": texte, "resultat": inverser(texte)}


# Route compter_voyelles : renvoie le nombre de voyelles du texte.
@app.get("/compter_voyelles/{texte}")
def route_compter_voyelles(texte: str):
    return {"texte": texte, "voyelles": compter_voyelles(texte)}


# Route celsius_fahrenheit : convertit des degrés Celsius en Fahrenheit.
@app.get("/celsius_fahrenheit/{c}")
def route_celsius_fahrenheit(c: float):
    return {"celsius": c, "fahrenheit": celsius_fahrenheit(c)}


# Route km_miles : convertit des kilomètres en miles.
@app.get("/km_miles/{km}")
def route_km_miles(km: float):
    return {"km": km, "miles": km_miles(km)}


# Route euros_devise : convertit un montant en euros vers une autre devise.
@app.get("/euros_devise/{montant}/{devise}")
def route_euros_devise(montant: float, devise: str):
    return {
        "montant": montant,
        "devise": devise.upper(),
        "resultat": euros_devise(montant, devise),
    }