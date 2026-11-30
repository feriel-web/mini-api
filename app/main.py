
from fastapi import FastAPI, HTTPException

from app.outils.math import est_premier

app = FastAPI(title="Mini API")


# Route de santé : permet de vérifier que l'API est bien en marche.
@app.get("/sante")
def sante():
    return {"statut": "ok"}


@app.get("/est_premier/{n}")
def route_est_premier(n: int):
    try:
        return {"n": n, "est_premier": est_premier(n)}
    except ValueError as e:
        raise HTTPException(400, detail=str(e))
