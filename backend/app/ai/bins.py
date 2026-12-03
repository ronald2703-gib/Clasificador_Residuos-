_VIDRIO = {"bin_color": "Blanca", "recyclable": True, "instruction": "Enjuágalo y retira las tapas."}

BINS = {
    "cardboard":   {"bin_color": "Blanca", "recyclable": True,  "instruction": "Que esté limpio, seco y aplanado."},
    "glass":       _VIDRIO,
    "green-glass": _VIDRIO,
    "brown-glass": _VIDRIO,
    "white-glass": _VIDRIO,
    "metal":       {"bin_color": "Blanca", "recyclable": True,  "instruction": "Enjuaga la lata y aplástala si puedes."},
    "paper":       {"bin_color": "Blanca", "recyclable": True,  "instruction": "Debe estar limpio y seco. Si está sucio de comida, va en la Negra."},
    "plastic":     {"bin_color": "Blanca", "recyclable": True,  "instruction": "Enjuágalo, vacíalo y aplástalo."},
    "biological":  {"bin_color": "Verde",  "recyclable": True,  "instruction": "Restos de comida y residuos agrícolas."},
    "trash":       {"bin_color": "Negra",  "recyclable": False, "instruction": "Residuo no aprovechable."},
    # PROVISIONALES: el equipo debe decidirlos
    "clothes":     {"bin_color": "Negra",   "recyclable": False, "instruction": "Si está en buen estado, mejor donarla."},
    "shoes":       {"bin_color": "Negra",   "recyclable": False, "instruction": "Si están en buen estado, mejor donarlos."},
    "battery":     {"bin_color": "Ninguna", "recyclable": False, "instruction": "No va en ninguna caneca: llévala a un punto de recolección de pilas."},
}

SIN_REGLA = {"bin_color": "Ninguna", "recyclable": False, "instruction": "No pude identificar el residuo. Acércalo más a la cámara o mejora la luz."}

def get_bin(material: str) -> dict:
    return BINS.get(material.lower().strip(), SIN_REGLA)
