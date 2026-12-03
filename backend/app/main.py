import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from app.routers.waste import router as waste_router

app = FastAPI(
    title="API Clasificador de Residuos",
    description="Clasificación de residuos sólidos para puntos ecológicos (Resolución 2184).",
    version="0.1.0",
)

app.include_router(waste_router)

@app.get("/", tags=["Estado"])
def root():
    return {
        "mensaje": "API Clasificador de Residuos activa (Resolución 2184)",
        "docs": "/docs",
        "endpoints": {
            "classify": "/api/v1/waste/classify",
            "categories": "/api/v1/waste/categories",
        },
    }



# En producción, ALLOWED_ORIGINS contiene el dominio de Vercel.
origins = [
    o.strip().rstrip("/")
    for o in os.getenv(
        "ALLOWED_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000"
    ).split(",")
    if o.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class HealthResponse(BaseModel):
    status: str = Field(examples=["ok"])
    service: str = Field(examples=["waste-classifier-api"])


@app.get(
    "/health",
    response_model=HealthResponse,
    summary="Estado del servicio",
    description="Permite verificar que la API está activa.",
    tags=["Sistema"],
)
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="waste-classifier-api")
