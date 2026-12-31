# Nunca más niños rehenes

Sitio institucional estático de la comunidad **Nunca más niños rehenes** (Argentina), que trabaja sobre falsas denuncias y sobre violencia institucional policial y judicial.

> El sitio no recibe denuncias ni funciona como línea de urgencia. La orientación se da por [WhatsApp](https://wa.me/5491162087668) y [correo](mailto:azulaemilise@gmail.com).

🌐 **Sitio en vivo:** <https://nunca-mas-ninos-rehenes.vercel.app>

Cada push a `main` se publica automáticamente en Vercel mediante GitHub Actions (ver [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)).

## Qué incluye

Seis páginas HTML en español rioplatense:

- `index.html` — Inicio: el problema, el mecanismo en cinco pasos y el impacto familiar.
- `organizacion.html` — Misión, objetivos y formas de participar.
- `que-hacemos.html` — Acompañamiento, investigación e incidencia.
- `actualidad.html` — Directorio de canales (foro y WhatsApp).
- `recursos.html` — Los primeros siete pasos y la herramienta RADAR-NGO.
- `contacto.html` — Orientación y voluntariado.

Además: `404.html` (página de error con navegación completa), tarjeta de compartir `assets/og.jpg`, `robots.txt`, `sitemap.xml`, `site.webmanifest` e iconos para celular y pestaña.

## Cómo verlo en local

No requiere instalación ni dependencias:

```bash
python3 -m http.server 8000
# abrir http://localhost:8000
```

Para verlo en el celular (misma red Wi‑Fi), abrí el servidor en todas las interfaces y usá la IP local de la computadora:

```bash
python3 -m http.server 8001 --bind 0.0.0.0
# en el celular: http://<IP-local-de-la-computadora>:8001  (ej. http://192.168.2.106:8001)
```

## Publicación

El sitio se publica tal cual en cualquier hosting estático. En Vercel, con la CLI:

```bash
./deploy-vercel.sh            # despliegue a producción
./deploy-vercel.sh --preview  # URL de preview (no toca producción)
```

## Compartir, buscadores e iconos

- **Tarjeta para WhatsApp y redes:** `assets/og.jpg` (1200×630). Las seis páginas incluyen etiquetas Open Graph, Twitter Card y `<link rel="canonical">`. La tarjeta se regenera desde `docs/og-template.html` con `python3 docs/generar-og.py` (necesita Chrome/Chromium y Pillow).
- **Buscadores:** `robots.txt` y `sitemap.xml` con las seis páginas.
- **Celular / pantalla de inicio:** `site.webmanifest` más `assets/icon-192.png`, `assets/icon-512.png`, `assets/icon-maskable-512.png`, `assets/apple-touch-icon.png` y `favicon.ico`. Los iconos derivados se regeneran con `python3 docs/generar-iconos.py` (necesita Pillow).
- **Página de error:** `404.html`, con `noindex` y navegación completa; Vercel la sirve automáticamente con estado HTTP 404 para cualquier ruta inexistente.

> Si el sitio cambia de dominio hay que actualizar la URL base (hoy `https://nunca-mas-ninos-rehenes.vercel.app`) en: las etiquetas `canonical`, `og:url` y `og:image` de las seis páginas, `sitemap.xml` y `robots.txt`.

## Principios del sitio

- HTML, CSS y JavaScript sin frameworks ni dependencias; los estilos viven en `assets/estilos.css`.
- Sin formularios, cookies, rastreadores ni peticiones a terceros al cargar las páginas (los únicos destinos externos son los enlaces que la persona elige: WhatsApp, correo y el foro).
- Contacto solo por correo y WhatsApp; el sitio no recolecta datos personales.
- Los casos se publican únicamente anonimizados, conforme a la Ley 25.326.
- El contenido legal pendiente (nombre de la organización, jurisdicción, inscripción, cifras reales) está marcado como tal y no se inventa.

Las decisiones de producto y de diseño están registradas en [`PRODUCT.md`](PRODUCT.md) y en [`docs/`](docs/).
