import io
from PIL import Image
from transformers import pipeline
from app.ai.bins import get_bin

MODEL_ID = "Rhushik/wastemanage"
UMBRAL = 0.5
_modelo = None


def _cargar_modelo():
    global _modelo
    if _modelo is None:
        _modelo = pipeline("image-classification", model=MODEL_ID, device=-1)
    return _modelo


def classify_image(image_bytes: bytes) -> dict:
    imagen = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    resultado = _cargar_modelo()(imagen, top_k=1)[0]
    confianza = round(resultado["score"], 4)

    if confianza < UMBRAL:
        regla = get_bin("")
        material = "desconocido"
    else:
        material = resultado["label"].lower()
        regla = get_bin(material)

    return {
        "material": material,
        "bin_color": regla["bin_color"],
        "recyclable": regla["recyclable"],
        "confidence": confianza,
        "instruction": regla["instruction"],
    }
