#!/usr/bin/env python3
"""Regenera la tarjeta para redes/WhatsApp assets/og.jpg (1200x630).

Renderiza docs/og-template.html con Chrome/Chromium headless a escala 2x y
reduce el PNG resultante con Pillow. No corre en el sitio: es una herramienta
de mantenimiento que se ejecuta solo cuando cambia la tarjeta.

Desde la raiz del repo:  python3 docs/generar-og.py
Requiere Chrome/Chromium y Pillow.
"""
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLA = RAIZ / "docs" / "og-template.html"
SALIDA = RAIZ / "assets" / "og.jpg"

CANDIDATOS = ("google-chrome", "google-chrome-stable", "chromium",
              "chromium-browser", "chrome")
chrome = next((c for c in CANDIDATOS if shutil.which(c)), None)
if chrome is None:
    raise SystemExit("No se encontro Chrome/Chromium en el PATH.")

with tempfile.TemporaryDirectory() as tmp:
    crudo = Path(tmp) / "og-2x.png"
    subprocess.run(
        [
            chrome,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=1200,630",
            f"--screenshot={crudo}",
            PLANTILLA.as_uri(),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    imagen = Image.open(crudo).convert("RGB")
    imagen = imagen.resize((1200, 630), Image.LANCZOS)
    imagen.save(SALIDA, "JPEG", quality=90, optimize=True, progressive=True)

print(f"escribi {SALIDA.relative_to(RAIZ)} "
      f"({SALIDA.stat().st_size // 1024} KB, 1200x630)")
