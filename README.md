# DataCore — Sistema de gestión de inventario

DataCore es una aplicación web para administrar inventario, productos, categorías, clientes, proveedores, compras, ventas y reportes para microempresas.

## Arquitectura

```text
React + TypeScript → FastAPI → SQLAlchemy → PostgreSQL
```

## Tecnologías

- **Frontend:** React, TypeScript y Vite.
- **Backend:** Python y FastAPI.
- **Persistencia:** PostgreSQL mediante SQLAlchemy y el controlador Psycopg 3.
- **Autenticación:** JWT y contraseñas protegidas con PBKDF2-HMAC-SHA256.

## Requisitos

- Python 3.10 o superior.
- Node.js y npm.
- PostgreSQL instalado y ejecutándose localmente.

## Configurar PostgreSQL

1. Crea una base de datos llamada `datacore` en PostgreSQL.
2. Abre una terminal en `backend`.
3. Copia `.env.example` como `.env`.
4. Edita `DATABASE_URL` con el usuario, contraseña, host y puerto de tu PostgreSQL.
5. Cambia `JWT_SECRET` por una clave larga y privada.

Ejemplo de conexión:

```env
DATABASE_URL=postgresql+psycopg://postgres:TU_PASSWORD@localhost:5432/datacore
JWT_SECRET=REEMPLAZA_POR_UNA_CLAVE_ALEATORIA
JWT_EXPIRE_MINUTES=480
```

Ejecuta el esquema SQL `database/01_esquema.sql` sobre la base de datos `datacore` desde pgAdmin o psql.

## Ejecutar el backend (Windows PowerShell)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python crear_admin.py
python -m uvicorn main:app --reload
```

La API y su documentación interactiva estarán disponibles en `http://127.0.0.1:8000` y `http://127.0.0.1:8000/docs`.

## Ejecutar el frontend

En otra terminal:

```powershell
cd frontend
npm install
npm run dev
```

Configura `VITE_API_URL` según el archivo `frontend/.env.example` si la URL de la API es diferente a la predeterminada.

## Estructura

```text
DataCore/
├── backend/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── main.py
│   ├── database.py
│   ├── auth.py
│   ├── crear_admin.py
│   ├── requirements.txt
│   └── .env.example
├── database/
│   ├── 01_esquema.sql
│   └── 03_consultas_ejemplo.sql
├── frontend/
│   ├── src/
│   ├── package.json
│   └── package-lock.json
├── .gitignore
└── README.MD
```

## Manejo de errores

Las operaciones de escritura confirman sus transacciones mediante una función que ejecuta `try/except` y `rollback()` cuando SQLAlchemy informa un error. FastAPI también centraliza los errores de base de datos y los errores inesperados, registrando el detalle técnico en el servidor y devolviendo mensajes controlados al cliente.

## Seguridad

No compartas el archivo `backend/.env` ni publiques sus claves. El archivo `.env` está excluido de Git; comparte únicamente `.env.example` sin credenciales reales.

## Autores

- Kevin Stiven Simbaqueba Valero
- Asly Deyiney Osorio López
- Dilan Felipe Riveros González
