# backend/app/routers/waste.py
from fastapi import APIRouter, File, HTTPException, UploadFile

from app.ai.bins import BINS
from app.ai.classifier import classify_image
from app.schemas.classification import ClassificationResult

router = APIRouter(prefix="/api/v1/waste", tags=["Residuos"])

TIPOS_PERMITIDOS = {"image/jpeg", "image/png", "image/webp"}
MAX_BYTES = 5 * 1024 * 1024  # 5 MB


@router.post(
    "/classify",
    response_model=ClassificationResult,
    summary="Clasifica un residuo a partir de una imagen",
    description=(
        "Recibe una imagen en `multipart/form-data` (`file`) y devuelve el material "
        "identificado, la caneca correspondiente según la Resolución 2184 "
        "(Blanca, Verde o Negra), si es reciclable y el nivel de confianza."
    ),
    responses={
        400: {"description": "El archivo no es una imagen válida (JPEG, PNG o WebP) o no pudo leerse."},
        413: {"description": "La imagen supera el límite permitido de 5 MB."},
        503: {"description": "El modelo de IA no está disponible en este momento."},
    },
)
async def classify(file: UploadFile = File(..., description="Imagen del residuo (máx. 5 MB)")):
    if file.content_type not in TIPOS_PERMITIDOS:
        raise HTTPException(
            status_code=400,
            detail="El archivo debe ser una imagen válida (JPEG, PNG o WebP).",
        )

    datos = await file.read()
    if not datos:
        raise HTTPException(status_code=400, detail="El archivo está vacío.")

    if len(datos) > MAX_BYTES:
        raise HTTPException(
            status_code=413,
            detail="La imagen pesa más de 5 MB.",
        )

    try:
        resultado = classify_image(datos)
        if resultado is None:
            raise RuntimeError("El modelo devolvió una respuesta vacía.")
        return resultado
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=f"No se pudo procesar la imagen: {exc}") from exc
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="El modelo de IA no está disponible temporalmente.",
        ) from exc


@router.get(
    "/categories",
    summary="Lista los materiales y sus reglas de caneca",
    description=(
        "Retorna el catálogo de materiales configurados y su regla de caneca "
        "de acuerdo con la Resolución 2184."
    ),
    responses={
        200: {"description": "Catálogo de materiales y canecas obtenido correctamente."},
    },
)
def categories():
    return BINS