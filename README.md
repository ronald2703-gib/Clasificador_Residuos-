# ♻️ Ecofiltro: Clasificador de Residuos Sólidos para Puntos Ecológicos

> Apunta la cámara a un residuo y la inteligencia artificial te dice **en qué caneca va**: **Blanca**, **Verde** o **Negra**, según la **Resolución 2184 de 2019** del Ministerio de Ambiente de Colombia.

Proyecto 3 de la asignatura **Análisis y Desarrollo de Software**.

---

## 🌐 Enlaces del proyecto

| Parte | Enlace |
| --- | --- |
| 🖥️ Frontend (Django en Vercel) | https://clasificador-residuos-jade.vercel.app |
| ⚙️ Backend (FastAPI en Railway) | https://clasificadorresiduos-production-19e5b9b6.up.railway.app |
| 📚 Documentación Swagger | https://clasificadorresiduos-production-19e5b9b6.up.railway.app/docs |

> ⏳ El backend corre en un plan gratuito. Si lleva un rato sin uso, la primera petición puede tardar cerca de un minuto en responder mientras el servicio despierta y carga el modelo.

---

## 👥 Equipo

| Integrante | Rol |
| --- | --- |
| **Natalia Suárez** | Backend y API: FastAPI, endpoints, validaciones y Swagger |
| **Juan Pablo Zapata** | Inteligencia artificial: modelo, procesamiento de imagen y reglas de canecas |
| **Sebastián Monsalve** | Frontend en Django: interfaz y tarjeta de resultado |
| **José Ismael Vidarte** | Cámara web y experiencia de usuario |
| **Ronald Luna** (líder) | DevOps, QA y documentación: repositorio, flujo de Git, despliegue y pruebas |

---

## 🎯 ¿Qué problema resuelve?

Separar bien los residuos no es fácil: muchas personas no saben si un envase va en la caneca blanca, la verde o la negra. **Ecofiltro** convierte el celular o el computador en un asistente de reciclaje: tomas una foto del objeto y la aplicación te dice qué material es, en qué caneca depositarlo y cómo prepararlo.

---

## ⚙️ ¿Cómo funciona?

1. 📷 El usuario abre la página y permite el acceso a la cámara (en el celular usa la trasera).
2. 🖼️ Al pulsar **Analizar residuo**, la página toma una foto y la envía al backend.
3. 🤖 El backend clasifica la imagen con un modelo preentrenado de Hugging Face.
4. 🗑️ El material detectado se convierte en una caneca (Blanca, Verde o Negra), con una instrucción de disposición.
5. ✅ La página muestra el material, la caneca recomendada, la confianza del modelo y qué hacer con el residuo.

```
Navegador (cámara)  ──►  Frontend Django (Vercel)  ──►  API FastAPI (Railway)  ──►  Modelo de IA (Hugging Face)
       ▲                                                                                      │
       └──────────────────────────  material · caneca · confianza · instrucción  ◄───────────┘
```

---

## 🗑️ Canecas (Resolución 2184 de 2019)

| Caneca | Qué va | Reciclable |
| --- | --- | --- |
| ⚪ **Blanca** | Plástico, vidrio, metal, papel y cartón (limpios y secos) | Sí |
| 🟢 **Verde** | Residuos orgánicos aprovechables | Sí |
| ⚫ **Negra** | Residuos no aprovechables | No |

**Materiales que reconoce el modelo y su caneca:**

| Material | Caneca |
| --- | --- |
| Cartón, papel, plástico, metal, vidrio (verde, blanco y marrón) | ⚪ Blanca |
| Residuo orgánico (`biological`) | 🟢 Verde |
| Residuo no aprovechable (`trash`) | ⚫ Negra |
| Ropa y calzado | ⚫ Negra (criterio provisional del equipo) |
| Pilas | ⏳ Pendiente de definir |

Si la confianza del modelo es menor a **50 %**, la API responde `desconocido` y pide acercar el objeto o mejorar la luz.

---

## 🧰 Tecnologías y herramientas

### 🤖 Inteligencia artificial
| Herramienta | Uso |
| --- | --- |
| **Hugging Face Transformers** | Pipeline de clasificación de imágenes |
| **Modelo `Rhushik/wastemanage`** | Modelo preentrenado que identifica el tipo de residuo |
| **PyTorch** | Motor de ejecución del modelo (CPU) |
| **Pillow** | Lectura y conversión de la imagen recibida |

### ⚙️ Backend
| Herramienta | Uso |
| --- | --- |
| **Python 3.12** | Lenguaje del backend |
| **FastAPI** | API REST y documentación automática (Swagger) |
| **Uvicorn** | Servidor ASGI |
| **Pydantic** | Modelos de respuesta y validación |
| **python-multipart** | Recepción de imágenes (`multipart/form-data`) |
| **CORS (CORSMiddleware)** | Solo permite peticiones desde el frontend autorizado |

### 🖥️ Frontend
| Herramienta | Uso |
| --- | --- |
| **Django 5** | Servidor web y plantillas |
| **HTML, CSS y JavaScript** | Interfaz responsive, sin librerías externas de interfaz |
| **API `getUserMedia`** | Acceso a la cámara del dispositivo |
| **Canvas, `FormData` y `fetch`** | Captura de la foto y envío a la API |
| **Google Fonts** | Tipografía Plus Jakarta Sans |

### 🚀 Despliegue y trabajo en equipo
| Herramienta | Uso |
| --- | --- |
| **Railway** | Hospedaje del backend |
| **Vercel** | Hospedaje del frontend |
| **Git y GitHub** | Control de versiones, ramas y Pull Requests |
| **Reglas de rama (rulesets)** | `main` protegida: solo recibe Pull Requests |

---

## 📁 Estructura del repositorio

```
.
├── backend/                     ⚙️ API FastAPI
│   ├── app/
│   │   ├── ai/
│   │   │   ├── classifier.py    🤖 Carga el modelo y clasifica la imagen
│   │   │   └── bins.py          🗑️ Reglas de caneca por material
│   │   ├── routers/
│   │   │   └── waste.py         🔌 Endpoints de residuos
│   │   ├── schemas/
│   │   │   └── classification.py  📐 Modelos Pydantic de la respuesta
│   │   └── main.py              🚪 Aplicación, CORS y /health
│   ├── probar_caneca.py         🧪 Script para probar el modelo con una foto
│   ├── requirements.txt
│   └── .python-version
├── frontend/                    🖥️ Aplicación Django
│   ├── config/                  ⚙️ settings, urls y wsgi
│   ├── web/
│   │   ├── templates/web/       🧩 home.html y la tarjeta de resultado
│   │   ├── static/web/
│   │   │   ├── css/styles.css   🎨 Estilos responsive
│   │   │   ├── js/camera.js     📷 Cámara y envío a la API
│   │   │   ├── js/results.js    🃏 Tarjeta con el resultado
│   │   │   └── img/             🖼️ Canecas y favicon
│   │   └── views.py
│   ├── manage.py
│   ├── requirements.txt
│   └── vercel.json
└── README.md
```

---

## 🔌 API

Base de la API: `/api/v1/waste`

| Método | Ruta | Descripción |
| --- | --- | --- |
| `POST` | `/api/v1/waste/classify` | Recibe una imagen (campo `file`) y devuelve el material, la caneca, si es reciclable, la confianza y la instrucción |
| `GET` | `/api/v1/waste/categories` | Catálogo de materiales y reglas de caneca |
| `GET` | `/health` | Comprobación de estado del servicio |
| `GET` | `/docs` | Documentación interactiva (Swagger) |

**Ejemplo de respuesta de `POST /api/v1/waste/classify`:**

```json
{
  "material": "cardboard",
  "bin_color": "Blanca",
  "recyclable": true,
  "confidence": 0.9971,
  "instruction": "Que esté limpio, seco y aplanado."
}
```

**Errores controlados:**

| Código | Cuándo ocurre |
| --- | --- |
| `400` | El archivo no es una imagen válida (JPEG, PNG o WebP), está vacío o no se pudo leer |
| `413` | La imagen supera los 5 MB |
| `503` | El modelo de IA no está disponible en ese momento |

---

## 💻 Ejecutar en local

Se necesita **Python 3.12**. Los comandos son para PowerShell (Windows).

### 1. Backend
Desde la carpeta `backend`:

```powershell
python -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt
.\venv\Scripts\python -m uvicorn app.main:app --port 8001
```

La primera ejecución descarga el modelo desde Hugging Face (pesa varios cientos de MB). Documentación en `http://127.0.0.1:8001/docs`.

Para probar el modelo con una foto, desde `backend`:

```powershell
.\venv\Scripts\python probar_caneca.py foto.jpg
```

### 2. Frontend
Desde la carpeta `frontend`, en otra terminal:

```powershell
python -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt
$env:BACKEND_URL="http://127.0.0.1:8001"
.\venv\Scripts\python manage.py runserver
```

Abre `http://127.0.0.1:8000`.

---

## 🔐 Variables de entorno

| Dónde | Variable | Para qué sirve |
| --- | --- | --- |
| Backend | `ALLOWED_ORIGINS` | Direcciones del frontend permitidas por CORS (separadas por coma, sin `/` al final) |
| Frontend | `BACKEND_URL` | Dirección del backend al que la página envía las fotos |
| Frontend | `DJANGO_SECRET_KEY` | Clave secreta de Django (solo en producción) |

> Las claves y los archivos `.env` no se suben al repositorio.

---

## 🌿 Flujo de trabajo con Git

- `main`: rama de entrega, **protegida**. Solo recibe Pull Requests desde `develop`.
- `develop`: rama de integración del equipo.
- Cada integrante trabaja en su propia rama y abre Pull Request a `develop`.
- Cada entrega se une a `main` con **Squash and merge**, para dejar un commit por etapa.

| # | Fecha | Commit |
| --- | --- | --- |
| 1 | 1 dic | `feat(setup)`: estructura base del proyecto Django y FastAPI con configuración de despliegue |
| 2 | 2 dic | `feat(ai-core)`: integración de modelo preentrenado y lógica de procesamiento de imagen |
| 3 | 3 dic | `feat(api)`: implementación de endpoints REST y documentación detallada en Swagger |
| 4 | 4 dic | `feat(ui-cam)`: interfaz gráfica en Django con captura de cámara web y consumo de API |

---

## ⚠️ Limitaciones

- El modelo puede equivocarse con mala iluminación, fondos complicados o varios objetos en la imagen.
- Los servicios gratuitos se duermen tras un tiempo sin uso, así que la primera petición puede tardar.
- Las pilas no tienen una regla definida todavía.
- La regla para ropa y calzado es provisional.
- El modelo solo reconoce las categorías con las que fue entrenado.

## 🚀 Mejoras futuras

- Definir con claridad la disposición de pilas y otros residuos especiales.
- Añadir más categorías, como residuos electrónicos.
- Mostrar una segunda opción cuando la confianza del modelo sea baja.
- Guardar un historial de clasificaciones.
- Mostrar puntos de recolección cercanos.

---

<p align="center">Hecho con 💚 por el equipo de <b>Análisis y Desarrollo de Software</b></p>