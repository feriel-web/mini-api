

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.reponse import reponse


# ValueError levée par une fonction (ex : nombre négatif) -> 400.
async def gerer_value_error(request: Request, exc: ValueError) -> JSONResponse:
    return JSONResponse(status_code=400, content=reponse(erreur=str(exc)))


# Paramètre au mauvais type (ex : /factorielle/abc) -> 422.
async def gerer_validation(request: Request, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(status_code=422, content=reponse(erreur="Paramètre invalide"))


# Autres erreurs HTTP (ex : route inconnue -> 404).
async def gerer_http(request: Request, exc: HTTPException) -> JSONResponse:
    return JSONResponse(status_code=exc.status_code, content=reponse(erreur=str(exc.detail)))


# Enregistre tous les gestionnaires d'erreurs dans l'application.
def enregistrer_erreurs(app: FastAPI) -> None:
    app.add_exception_handler(ValueError, gerer_value_error)
    app.add_exception_handler(RequestValidationError, gerer_validation)
    app.add_exception_handler(HTTPException, gerer_http)