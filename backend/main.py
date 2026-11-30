import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from fastapi.middleware.cors import CORSMiddleware
from routers import (
    auth,
    catalogo,
    compras,
    clientes,
    proveedores,
    reportes,
    ubicacion,
    usuarios,
    ventas,
)
logger = logging.getLogger("datacore")
app = FastAPI()

@app.get("/")

def inicio():
    return {"status": "ok", "service": "DataCore API", "version": "1.0.0"}

@app.exception_handler(SQLAlchemyError)
async def error_base_datos(request: Request, exc: SQLAlchemyError):
    """Registra el error técnico y devuelve un mensaje seguro al frontend."""
    logger.exception("Error al consultar o guardar información en PostgreSQL", exc_info=exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Ocurrió un error al procesar la información en la base de datos."},
    )


@app.exception_handler(Exception)
async def error_no_controlado(request: Request, exc: Exception):
    """Evita exponer detalles internos cuando ocurre un error inesperado."""
    logger.exception("Error inesperado en DataCore", exc_info=exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Ocurrió un error interno. Intenta nuevamente."},
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def inicio():
    return {"status": "ok", "service": "DataCore API", "version": "1.0.0"}


@app.get("/health")
def health():
    return {"status": "healthy"}


app.include_router(auth.router, prefix="/auth", tags=["Autenticacion"])
app.include_router(usuarios.router, prefix="/usuarios", tags=["Usuarios"])
app.include_router(clientes.router, prefix="/clientes", tags=["Clientes"])
app.include_router(proveedores.router, prefix="/proveedores", tags=["Proveedores"])
app.include_router(catalogo.router, tags=["Catalogo"])
app.include_router(compras.router, prefix="/ordenes-compra", tags=["Compras"])
app.include_router(ventas.router, prefix="/ventas", tags=["Ventas"])
app.include_router(ubicacion.router, prefix="/ubicacion", tags=["Ubicacion"])
app.include_router(reportes.router, prefix="/reportes", tags=["Reportes"])
