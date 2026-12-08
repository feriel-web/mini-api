
from fastapi import FastAPI, HTTPException

from app.outils.math import est_premier, factorielle
from app.outils.texte import est_palindrome

app = FastAPI(title="Mini API")


# Route de santé : permet de vérifier que l'API est bien en marche.
@app.get("/sante")
def sante():
    return {"statut": "ok"}


# Route factorielle : calcule la factorielle d'un nombre.
@app.get("/factorielle/{n}")
def route_factorielle(n: int):
    try:
        return {"n": n, "resultat": factorielle(n)}
    except ValueError as e:
        raise HTTPException(400, detail=str(e))


# Route est_premier : vérifie si un nombre est premier.
@app.get("/est_premier/{n}")
def route_est_premier(n: int):
    try:
        return {"n": n, "est_premier": est_premier(n)}
    except ValueError as e:
        raise HTTPException(400, detail=str(e))


    

from fastapi import APIRouter, FastAPI

from app.outils.math import pgcd

router = APIRouter()

@router.get("/pgcd/{a}/{b}")
def calculer_pgcd(a: int, b: int):
    try:
        resultat = pgcd(a, b)
        return {
            "a": a,
            "b": b,
            "pgcd": resultat
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# Route est_palindrome : vérifie si un texte se lit pareil dans les deux sens.
@app.get("/est_palindrome/{texte}")
def route_est_palindrome(texte: str):
    try:
        return {"texte": texte, "est_palindrome": est_palindrome(texte)}
    except ValueError as e:
        raise HTTPException(400, detail=str(e))