# FastFood Express Web

Este proyecto es un sitio web estático con un backend local en Python (FastAPI).

## Requisitos

- Node.js y npm
- Python 3.10+ (o compatible)
- `uvicorn` y `fastapi` en el backend

## Configuración inicial

1. Instalar dependencias de Node.js:

```bash
npm install
```

2. Instalar dependencias de Python para el backend:

```bash
pip install -r backend/requirements.txt
```

## Ejecutar el frontend con Node.js

```bash
npm start
```

Luego abre `http://localhost:3000` en tu navegador.

## Ejecutar el backend Python

```bash
npm run start:api
```

El backend quedará disponible en `http://127.0.0.1:8000`.

## Nota

El sitio web consume la API local en `http://127.0.0.1:8000`.
