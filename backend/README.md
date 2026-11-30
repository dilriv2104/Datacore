# Backend DataCore

La API está construida con FastAPI y Python. Recibe las solicitudes del frontend, valida los datos, aplica las reglas de negocio y consulta PostgreSQL mediante SQLAlchemy.

## Archivos principales

- `main.py`: crea la aplicación FastAPI, registra los routers y centraliza el manejo de errores.
- `database.py`: configura SQLAlchemy, abre/cierra sesiones y confirma transacciones con `try/except` y `rollback`.
- `auth.py`: hash de contraseñas, JWT, autenticación y roles.
- `crear_admin.py`: crea el primer administrador desde la terminal.
- `models/`: representa las tablas de PostgreSQL mediante clases SQLAlchemy.
- `schemas/`: define y valida los datos de entrada y salida con Pydantic.
- `routers/`: agrupa los endpoints por módulo.

## Configurar PostgreSQL

1. Crea la base de datos `datacore` en PostgreSQL.
2. Copia `.env.example` como `.env`.
3. Configura `DATABASE_URL` con tus credenciales locales y cambia `JWT_SECRET`.
4. Ejecuta `database/01_esquema.sql` sobre la base de datos.

Ejemplo de `DATABASE_URL`:

```env
DATABASE_URL=postgresql+psycopg://postgres:TU_PASSWORD@localhost:5432/datacore
JWT_SECRET=REEMPLAZA_POR_UNA_CLAVE_ALEATORIA
JWT_EXPIRE_MINUTES=480
```

## Crear el administrador inicial

El backend no crea datos automáticamente al arrancar. Para crear el primer administrador ejecuta `python crear_admin.py` desde esta carpeta.

## Manejo de errores

Las operaciones de escritura utilizan `guardar_cambios(db)`. Si PostgreSQL devuelve un error, la función ejecuta `rollback()` y propaga el error para que FastAPI responda con un mensaje controlado. Los errores inesperados también se registran en el servidor sin exponer detalles internos al frontend.

## Ejecutar en Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python crear_admin.py
python -m uvicorn main:app --reload
```

La documentación interactiva queda en `http://127.0.0.1:8000/docs`.
