from io import BytesIO
from typing import Dict, Any, Optional
from PIL import Image
from transformers import pipeline

from app.services.waste_rules import get_waste_rule

# Se usa caché en módulo para cargar el modelo una sola vez y reutilizarlo en cada petición.
_classifier_pipeline = None
MODEL_NAME = "yangy50/garbage-classification"


def _get_classifier():
    """Carga el pipeline de clasificación de imágenes bajo demanda."""
    global _classifier_pipeline
    if _classifier_pipeline is None:
        _classifier_pipeline = pipeline(
            task="image-classification",
            model=MODEL_NAME,
        )
    return _classifier_pipeline


def classify_waste_image(image_bytes: bytes, fallback_label: Optional[str] = None) -> Dict[str, Any]:
    """
    Recibe los bytes de una imagen y devuelve:
    {"material": ..., "bin_color": ..., "recyclable": ..., "confidence": ..., "instruction": ...}
    """
    image = Image.open(BytesIO(image_bytes)).convert("RGB")

    try:
        clf = _get_classifier()
        predictions = clf(image, top_k=1)
        top_pred = predictions[0]
        raw_label = top_pred["label"]
        confidence = round(float(top_pred["score"]), 4)
    except Exception:
        # Respaldo controlado si no hay internet o el modelo no está disponible en el entorno local.
        raw_label = fallback_label or "trash"
        confidence = 0.0

    rule_info = get_waste_rule(raw_label)

    return {
        "material": rule_info["material"],
        "bin_color": rule_info["bin_color"],
        "recyclable": rule_info["recyclable"],
        "confidence": confidence,
        "instruction": rule_info["instruction"],
    }