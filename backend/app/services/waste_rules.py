from typing import Dict, Any

# Tabla base según Resolución 2184 de 2019 (Colombia):
# - Blanca: Residuos aprovechables limpios y secos (plástico, cartón, papel, vidrio, metales).
# - Verde: Residuos orgánicos aprovechables (restos de comida, residuos de poda/jardín).
# - Negra: Residuos no aprovechables (servilletas/papel contaminado, icopor sucio, empaques metalizados).

WASTE_RULES: Dict[str, Dict[str, Any]] = {
    "plastic_bottle": {
        "bin_color": "Blanca",
        "recyclable": True,
        "instruction": "Enjuaga la botella, escúrrela y aplástala antes de depositarla en la caneca blanca.",
    },
    "cardboard": {
        "bin_color": "Blanca",
        "recyclable": True,
        "instruction": "Aplana las cajas de cartón y asegúrate de que estén secas y sin grasa.",
    },
    "paper": {
        "bin_color": "Blanca",
        "recyclable": True,
        "instruction": "Deposita papel limpio y seco en la caneca blanca; no incluyas papel higiénico ni servilletas.",
    },
    "glass": {
        "bin_color": "Blanca",
        "recyclable": True,
        "instruction": "Verifica que el vidrio esté entero o bien protegido, limpio y seco, y llévalo a la caneca blanca.",
    },
    "metal": {
        "bin_color": "Blanca",
        "recyclable": True,
        "instruction": "Enjuaga latas de aluminio o conservas y deposítalas en la caneca blanca.",
    },
    "organic": {
        "bin_color": "Verde",
        "recyclable": True,
        "instruction": "Deposita restos de alimentos crudos o cocinados, cáscaras o residuos vegetales en la caneca verde.",
    },
    "trash": {
        "bin_color": "Negra",
        "recyclable": False,
        "instruction": "Residuo no aprovechable: deposítalo en la caneca negra (ej. servilletas sucias, colillas o empaques mixtos).",
    },
}

# Mapeo flexible por si las etiquetas del modelo vienen con nombres distintos o en español/inglés.
LABEL_ALIASES: Dict[str, str] = {
    "plastic": "plastic_bottle",
    "plastic_bottle": "plastic_bottle",
    "botella_plastica": "plastic_bottle",
    "cardboard": "cardboard",
    "carton": "cardboard",
    "paper": "paper",
    "papel": "paper",
    "glass": "glass",
    "vidrio": "glass",
    "metal": "metal",
    "can": "metal",
    "organic": "organic",
    "biological": "organic",
    "compost": "organic",
    "trash": "trash",
    "general": "trash",
}


def get_waste_rule(raw_label: str) -> Dict[str, Any]:
    """Normaliza la etiqueta del modelo y retorna su regla de caneca según Resolución 2184."""
    normalized_key = LABEL_ALIASES.get(raw_label.strip().lower(), "trash")
    rule = WASTE_RULES.get(normalized_key, WASTE_RULES["trash"])
    return {
        "material": normalized_key,
        "bin_color": rule["bin_color"],
        "recyclable": rule["recyclable"],
        "instruction": rule["instruction"],
    }


def get_all_categories() -> Dict[str, Dict[str, Any]]:
    """Retorna el catálogo completo de materiales y reglas para GET /api/v1/waste/categories."""
    return WASTE_RULES