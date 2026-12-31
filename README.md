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

## Cómo verlo en local

No requiere instalación ni dependencias:

```bash
python3 -m http.server 8000
# abrir http://localhost:8000
```

## Publicación

El sitio se publica tal cual en cualquier hosting estático. En Vercel, con la CLI:

```bash
./deploy-vercel.sh            # despliegue a producción
./deploy-vercel.sh --preview  # URL de preview (no toca producción)
```

## Principios del sitio

- HTML, CSS y JavaScript sin frameworks ni dependencias; los estilos viven en `assets/estilos.css`.
- Sin formularios, cookies, rastreadores ni peticiones a terceros al cargar las páginas (los únicos destinos externos son los enlaces que la persona elige: WhatsApp, correo y el foro).
- Contacto solo por correo y WhatsApp; el sitio no recolecta datos personales.
- Los casos se publican únicamente anonimizados, conforme a la Ley 25.326.
- El contenido legal pendiente (nombre de la organización, jurisdicción, inscripción, cifras reales) está marcado como tal y no se inventa.

Las decisiones de producto y de diseño están registradas en [`PRODUCT.md`](PRODUCT.md) y en [`docs/`](docs/).
