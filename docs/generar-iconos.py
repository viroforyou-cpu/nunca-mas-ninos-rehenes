#!/usr/bin/env python3
"""Genera los iconos derivados del sitio a partir de assets/logo.png.

El logo fuente es un PNG circular de 256x256 con transparencia. Este script
crea:
  - favicon.ico            (16/32/48, conserva transparencia)
  - assets/icon-192.png    (fondo azul marca, logo con margen seguro)
  - assets/icon-512.png    (igual, 512)
  - assets/icon-maskable-512.png (logo dentro de la zona segura de Android)
  - assets/apple-touch-icon.png  (180x180 opaco para iOS)

No forma parte del sitio desplegable: corre solo cuando cambia el logo.
Requiere Pillow. Desde la raiz del repo:  python3 docs/generar-iconos.py
"""
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
LOGO = RAIZ / "assets" / "logo.png"
AZUL = (8, 20, 43, 255)  # #08142b, igual que --papel en estilos.css

logo = Image.open(LOGO).convert("RGBA")


def compuesto(tamano: int, diametro_logo: int) -> Image.Image:
    """Cuadrado azul marca con el logo centrado y escalado a `diametro_logo`."""
    lienzo = Image.new("RGBA", (tamano, tamano), AZUL)
    marca = logo.resize((diametro_logo, diametro_logo), Image.LANCZOS)
    offset = (tamano - diametro_logo) // 2
    lienzo.alpha_composite(marca, (offset, offset))
    return lienzo


def guardar(imagen: Image.Image, ruta: Path) -> None:
    imagen.convert("RGB").save(ruta, "PNG", optimize=True)
    print("escribi", ruta.relative_to(RAIZ), f"{ruta.stat().st_size // 1024} KB")


# Favicon multi-tamano con transparencia (las pestanas claras/oscuras lo resuelven).
favicon = logo
favicon.save(
    RAIZ / "favicon.ico",
    format="ICO",
    sizes=[(16, 16), (32, 32), (48, 48)],
)
print("escribi favicon.ico")

# Iconos de pantalla de inicio: el logo entra al ~78% para que el recorte del
# lanzador (circulo / squircle) no corte el texto del anillo.
guardar(compuesto(192, 150), RAIZ / "assets" / "icon-192.png")
guardar(compuesto(512, 400), RAIZ / "assets" / "icon-512.png")

# Maskable: zona segura del 80% del centro; el logo va al ~70%.
guardar(compuesto(512, 358), RAIZ / "assets" / "icon-maskable-512.png")

# Apple exige icono opaco; iOS aplica su propia mascara de esquinas.
guardar(compuesto(180, 140), RAIZ / "assets" / "apple-touch-icon.png")
