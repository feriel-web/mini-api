from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


# Transforme toute ValueError levée dans une route en erreur HTTP 400.
async def gerer_value_error(request: Request, exc: ValueError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": str(exc)})


# Enregistre le gestionnaire d'erreurs dans l'application.
def enregistrer_erreurs(app: FastAPI) -> None:
    app.add_exception_handler(ValueError, gerer_value_error)