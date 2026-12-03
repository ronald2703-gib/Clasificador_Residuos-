import sys
from app.ai.classifier import classify_image

foto = sys.argv[1]
r = classify_image(open(foto, "rb").read())

print(f"Material: {r['material']}")
print(f"Caneca:   {r['bin_color']}")
print(f"Confianza: {r['confidence']:.0%}")
# python probar_caneca.py bateria.jpg si quieren probar una imagen usen ese comando desde la terminal, cambiando el nombre de la imagen por la que quieran probar. y estar parados en backend
