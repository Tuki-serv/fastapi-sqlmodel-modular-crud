from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError

from app.routers.hero_router import router as hero_router
from app.utils.errores import manejar_http_exeptions, manejar_validaciones

from database import create_tables

def create_app() -> FastAPI:
    app = FastAPI(
        title="API Practica CRUD completo",
        description="Practica sobre la estructura de un crud persistente",
        version="1.0.0"
    )
    app.add_exception_handler(HTTPException, manejar_http_exeptions)
    app.add_exception_handler(RequestValidationError, manejar_validaciones)

    app.include_router(hero_router)

    @app.on_event("startup")
    def on_startup():
        create_tables()

    return app

app = create_app()