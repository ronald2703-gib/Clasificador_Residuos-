# Clasificador de Residuos Sólidos para Puntos Ecológicos

Aplicación web que usa la cámara del dispositivo y un modelo de inteligencia artificial para identificar un residuo y decir en qué caneca va, según los colores de la **Resolución 2184 de 2019** del Ministerio de Ambiente de Colombia: **Blanca**, **Verde** y **Negra**.

## Enlaces del proyecto

| Parte | Enlace |
| --- | --- |
| Frontend (Django en Vercel) | https://clasificador-residuos-jade.vercel.app |
| Backend (FastAPI en Railway) | https://clasificadorresiduos-production-19e5b9b6.up.railway.app |
| Documentación Swagger | https://clasificadorresiduos-production-19e5b9b6.up.railway.app/docs |

> El backend está en un plan gratuito: si lleva un rato sin uso puede tardar cerca de un minuto en responder la primera vez.

## Equipo

| Integrante | Rol |
| --- | --- |
| Natalia | Backend y API (FastAPI, endpoints y Swagger) |
| Juan Pablo | Inteligencia artificial (modelo y lógica de clasificación) |
| Sebastián | Frontend en Django (interfaz y tarjeta de resultado) |
| Ismael (Mael) | Cámara web y experiencia de usuario |
| Ronald Luna | DevOps, QA y documentación (líder del equipo) |

## Cómo funciona

1. El usuario abre la página y permite el acceso a la cámara (en el celular se usa la trasera).
2. Al pulsar **Analizar residuo**, la página toma una foto y la envía al backend.
3. El backend clasifica la imagen con un modelo preentrenado y la convierte en una caneca (Blanca, Verde o Negra).
4. La página muestra el material identificado, la caneca recomendada, la confianza del modelo y una instrucción de disposición.

```
Navegador (cámara)  ->  Frontend Django (Vercel)  ->  API FastAPI (Railway)  ->  Modelo de IA
```

## Canecas

| Caneca | Qué va | Reciclable |
| --- | --- | --- |
| Blanca | Plástico, vidrio, metal, papel y cartón (limpios y secos) | Sí |
| Verde | Residuos orgánicos aprovechables | Sí |
| Negra | Residuos no aprovechables | No |

## API

Base: `/api/v1/waste`

| Método | Ruta | Descripción |
| --- | --- | --- |
| POST | `/api/v1/waste/classify` | Recibe una imagen (campo `file`) y devuelve `material`, `bin_color`, `recyclable`, `confidence` e `instruction`. |
| GET | `/api/v1/waste/categories` | Lista las categorías que reconoce el modelo y su caneca. |
| GET | `/health` | Comprobación de estado del servicio. |

Errores controlados: `400` (archivo que no es una imagen válida), `413` (imagen demasiado grande) y `503` (modelo no disponible).

Documentación interactiva: `/docs` en el enlace del backend.

## Estructura del repositorio

```
backend/    API FastAPI, modelo de IA y reglas de canecas
frontend/   Aplicación Django (interfaz, cámara y consumo de la API)
```

## Ejecutar en local

**Backend** (desde `backend`):

```
python -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt
.\venv\Scripts\python -m uvicorn app.main:app --port 8001
```

**Frontend** (desde `frontend`, en otra terminal):

```
python -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt
$env:BACKEND_URL="http://127.0.0.1:8001"
.\venv\Scripts\python manage.py runserver
```

Abrir `http://127.0.0.1:8000`.

## Variables de entorno

| Dónde | Variable | Uso |
| --- | --- | --- |
| Backend | `ALLOWED_ORIGINS` | Direcciones del frontend permitidas por CORS. |
| Frontend | `BACKEND_URL` | Dirección del backend. |
| Frontend | `DJANGO_SECRET_KEY` | Clave secreta de Django (solo en producción). |

Las claves y los archivos `.env` no se suben al repositorio.

## Flujo de trabajo con Git

- `main`: rama de entrega, protegida. Solo recibe Pull Requests desde `develop`.
- `develop`: rama de integración del equipo.
- Cada integrante trabaja en su propia rama y abre Pull Request a `develop`.
- Cada entrega se une a `main` con *Squash and merge*, para dejar un commit por etapa.

## Limitaciones

- El modelo puede fallar con mala iluminación, objetos varios en la imagen o materiales poco comunes.
- El backend gratuito se duerme tras un rato sin uso.