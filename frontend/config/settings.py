import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Vercel y Railway definen sus propias variables automáticamente.
ON_VERCEL = "VERCEL" in os.environ
ON_RAILWAY = any(nombre.startswith("RAILWAY_") for nombre in os.environ)
EN_PRODUCCION = ON_VERCEL or ON_RAILWAY

DEBUG = not EN_PRODUCCION

if EN_PRODUCCION:
    SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
else:
    SECRET_KEY = "clave-solo-para-desarrollo-local"

ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
    ".vercel.app",
    ".railway.app",
]
CSRF_TRUSTED_ORIGINS = [
    "https://*.railway.app",
    "https://*.vercel.app",
]
BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8001").rstrip("/")

INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "web",
]

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

# WhiteNoise sirve los archivos estáticos cuando corre en Railway.
WHITENOISE_USE_FINDERS = True

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.middleware.common.CommonMiddleware",
]
ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": []},
    }
]
DATABASES = {}

LANGUAGE_CODE = "es-co"
TIME_ZONE = "America/Bogota"