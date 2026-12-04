import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Vercel define la variable VERCEL automáticamente.
ON_VERCEL = "VERCEL" in os.environ
DEBUG = not ON_VERCEL

if ON_VERCEL:
    SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
else:
    SECRET_KEY = "clave-solo-para-desarrollo-local"

ALLOWED_HOSTS = ["localhost", "127.0.0.1", ".vercel.app"]
BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8001").rstrip("/")

INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "web",
]

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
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
