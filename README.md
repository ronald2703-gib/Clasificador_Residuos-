# Clasificador de Residuos Sólidos para Puntos Ecológicos

Aplicación web que busca reducir la contaminación cruzada en las canecas de reciclaje,
indicando dónde depositar cada residuo según la Resolución 2184 de Colombia.

## Integrantes
| Rol | Nombre |
|---|---|
| Arquitecto Backend y FastAPI | Por definir |
| Especialista IA y Visión Artificial | Por definir |
| Desarrollador Frontend Django | Por definir |
| Especialista Interfaz de Cámara y UX | Por definir |
| DevOps, QA y Documentación | Por definir |

## Despliegue
- Frontend (Vercel): pendiente
- Backend (Render): pendiente
- Swagger: `<URL del backend>/docs`

## Estructura
- `backend/`: API en FastAPI
- `frontend/`: aplicación web en Django

## Ejecución local
Cada servicio usa su propia terminal y su propio entorno virtual.
En Windows se activa con `venv\Scripts\activate`; en Linux o Mac, con `source venv/bin/activate`.

### Backend (http://127.0.0.1:8001/docs)
    cd backend
    python -m venv venv
    (activar el entorno)
    pip install -r requirements.txt
    uvicorn app.main:app --reload --port 8001

### Frontend (http://127.0.0.1:8000)
    cd frontend
    python -m venv venv
    (activar el entorno)
    pip install -r requirements.txt
    python manage.py runserver

## Variables de entorno
| Servicio | Variable | Uso |
|---|---|---|
| Render | `ALLOWED_ORIGINS` | URL de Vercel, sin `/` final |
| Vercel | `BACKEND_URL` | URL de Render, sin `/` final |
| Vercel | `DJANGO_SECRET_KEY` | Clave secreta de Django |
