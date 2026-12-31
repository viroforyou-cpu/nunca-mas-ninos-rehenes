# Sitio web en español — falsas denuncias, violencia institucional policial y justicia (ONG argentina)

## Resumen

Se construye un sitio estático de seis páginas en castellano rioplatense, sobrio y sin rastreadores, para una organización de la sociedad civil argentina que trabaja sobre falsas denuncias y violencia institucional de la policía y el sistema de justicia. La función declarada es institucional y de suma de apoyo, no un canal de denuncia: el llamado principal es «sumate como voluntario», el contacto se resuelve con correo electrónico y WhatsApp sin formulario y sin recolección de datos, los casos se publican solo anonimizados, el lenguaje usa doble capa (resumen llano en voseo arriba, nota técnica con la norma citada debajo), no hay botón de donación en línea, no hay rastreadores, y el sitio aclara que no recibe denuncias ni funciona como línea de urgencia; la tarjeta con el 911 y la Línea 144 se quitó después, junto con los números del pie. La marca del sitio es «Nunca más niños rehenes» y el correo y el WhatsApp de contacto ya están cargados; el nombre legal, la jurisdicción, la inscripción y las cifras reales siguen con placeholder marcado hasta que lleguen. El sitio se publica en el subdominio gratuito del hosting y el dominio propio se agrega cuando haya nombre.

## Términos

**Violencia institucional** — Actos de violencia, abuso o arbitrariedad cometidos por agentes del Estado —policía, fuerzas de seguridad, operadores de justicia— en ejercicio de sus funciones.
*Evitar:* «brutalidad policial» como término general; «violencia policial» sola cuando el alcance incluye al Poder Judicial.

**Falsas denuncias** — Denuncias presentadas sin sustento real que provocan consecuencias graves sobre el denunciado; es la problemática central que nombra la organización.
*Evitar:* titulares sensacionalistas tipo «denuncia falsa del día».

**Organización de la sociedad civil (ONG)** — Entidad sin fines de lucro inscripta en Argentina; el sitio debe exhibir su inscripción ante la CNV y sus datos de contacto como señal de transparencia.
*Evitar:* «fundación» si no tiene esa forma jurídica; «ONG» en notas dirigidas a autoridades.

**Consulta / acompañamiento** — Canal del sitio para que una persona pida orientación; no es una denuncia formal ni una línea de urgencia.
*Evitar:* «denunciá acá»; «asesoramiento legal garantizado».

## Por qué

El pedido del usuario, textual: «build me a web site in Spanish related to falsas denuncias violencia institucionale de la policia y justicia for an non profit organization in Argentina». Es decir: un sitio en español para una organización sin fines de lucro de Argentina que aborda las falsas denuncias y la violencia institucional de la policía y la justicia.

## Decisiones fijadas

### Función principal del sitio (Q1) — respuesta: **A**

Institucional y de suma de apoyo: quiénes son, qué problema abordan, qué hicieron y un llamado claro a sumarse, con contacto a un clic. El eje más débil es ux: quien llega en una urgencia no encuentra ayuda inmediata, por lo que conviene un botón fijo «¿Necesitás orientación?» que lleve al canal de consulta.

| Opción | ux | correct | risk | cost |
|---|---|---|---|---|
| **A — Institucional + sumar apoyo** | mixed | good | good | good |
| B — Ayuda directa | good | mixed | poor | mixed |
| C — Incidencia y campaña | mixed | good | mixed | mixed |
| D — Recursos legales | good | good | mixed | mixed |

Perdieron: **B** promete una atención que el sitio por sí solo no puede sostener y expone a la organización a una expectativa de respuesta inmediata; **C** deja frío a quien no conoce a la organización y prioriza la evidencia sobre la credibilidad inicial; **D** expulsa al lector no jurídico y convierte el sitio en un repositorio que nadie mantendrá.

### Forma técnica y mantenimiento (Q2) — respuesta: **A**

Sitio estático (HTML/CSS/JS) publicado en hosting gratuito tipo GitHub Pages o Netlify. Cuesta cero, carga rápido en líneas lentas y no hay actualizaciones de seguridad que aplicar. Su eje más débil es risk, y ahí no es «se rompe» sino «depende de una persona»: cada cambio de texto requiere a alguien con git.

| Opción | ux | correct | risk | cost |
|---|---|---|---|---|
| **A — Sitio estático en hosting gratuito** | good | good | mixed | good |
| B — WordPress administrable pagado | good | mixed | mixed | poor |
| C — Framework con CMS headless | good | mixed | mixed | poor |
| D — Constructor visual Wix/Squarespace | good | good | mixed | poor |

Perdieron: **B** y **C** compran comodidad de edición a cambio de una factura mensual y una superficie de ataque permanente; **D** además genera lock-in sobre un servicio ajeno. Las tres descartadas cuestan plata cada mes, contra el criterio de costo cero del proyecto.

### Publicación de casos con datos reales (Q3) — respuesta: **A**

Solo casos anonimizados: hechos, cifras y aprendizajes, sin nombres, DNI, domicilios ni expedientes identificables. Protege a las personas y a la organización (Ley 25.326) sin sacrificar credibilidad. Su eje más débil es ux: un caso anonimizado convence menos que uno con nombre.

| Opción | ux | correct | risk | cost |
|---|---|---|---|---|
| **A — Solo casos anonimizados** | mixed | good | good | good |
| B — Casos con consentimiento escrito | good | good | mixed | mixed |
| C — Sin sección de casos | poor | good | good | good |
| D — Casos con expediente y resolución | good | mixed | poor | mixed |

Perdieron: **B** exige un protocolo de consentimiento escrito que la organización todavía no tiene; **C** pierde la capacidad de mostrar trabajo concreto; **D** es la peor opción reputacional y legal: un expediente mal citado es una demanda esperando.

### Canal de contacto (Q5) — respuesta: **B**

Correo electrónico visible y botón de WhatsApp que abre un chat con el número de la organización, sin formulario. No se guarda ni se le entrega a nadie ningún dato personal, no hay cupo mensual ni servicio externo que pueda dejar de funcionar. Su eje más débil es ux: llenar un formulario cuesta menos que abrir una aplicación.

| Opción | ux | correct | risk | cost |
|---|---|---|---|---|
| **A — Formulario vía servicio externo** | good | mixed | mixed | good |
| **B — Correo + WhatsApp, sin formulario** | mixed | good | good | good |
| C — Google Forms + WhatsApp | mixed | good | poor | good |
| D — Solo dirección postal y teléfono | poor | good | good | good |

Perdieron: **A** delega datos de gente vulnerable a un tercero; **C** entrega nombre, historia y teléfono de quien pide ayuda a Google; **D** no sirve a quien escribe desde el celular.

### Aspecto visual (Q7) — respuesta: **A**

Serio y sobrio: tema oscuro con la paleta «Azul profunda» (fondo `#08142B`, primario `#3F83F8`, acento ámbar `#F2B84B`, texto `#EAF0FA`), tipografía del sistema, sin fotos de personas. Es la opción más segura donde la credibilidad es el activo principal: carga al instante, no depende de conseguir fotos y no expone a nadie. Su eje más débil es ux, porque puede parecer frío.

| Opción | ux | correct | risk | cost |
|---|---|---|---|---|
| **A — Serio y sobrio** | mixed | good | good | good |
| B — Cercano y humano con fotos | good | good | mixed | mixed |
| C — Institucional con datos | mixed | good | good | mixed |
| D — Dramático y de campaña | good | mixed | poor | good |

Perdieron: **B** obliga a conseguir imágenes con consentimiento; **C** requiere producir gráficos que nadie mantendrá; **D** se arriesga a leerse sensacionalista en un tema donde el exceso jugaría en contra de la organización.

### Aportes en línea (Q8) — respuesta: **D**

Nada de aportes en línea: solo «sumate como voluntario». No habrá botón de Mercado Pago ni alias CBU en el sitio; el llamado a la acción principal de la home pasa a ser el voluntariado y la página de contacto queda preparada para agregar un medio de aporte más adelante si cambia la decisión.

| Opción | ux | correct | risk | cost |
|---|---|---|---|---|
| A — Botón de Mercado Pago | good | good | good | good |
| B — Alias o CBU copiable | mixed | good | good | good |
| C — Solo datos bancarios | poor | good | good | good |
| **D — Solo «sumate como voluntario»** | poor | good | mixed | good |

Perdieron: **A** suma una comisión por cada aporte y una dependencia de terceros; **B** y **C** ponen datos bancarios en un sitio cuyo titular todavía es un placeholder; la opción elegida deja la principal vía de financiamiento fuera del sitio, que es justamente su eje más débil (risk mixed: sin aportes online la financiamiento depende de otros canales).

### Registro de los textos (Q9) — respuesta: **C**

Doble capa: resumen llano en voseo arriba y, debajo, la nota técnica con la norma citada. Sirve a la persona que busca orientación y al abogado o periodista que busca precisión, sin dividir el sitio. Su eje más débil es cost, y ahí no es plata sino esfuerzo sostenido: cada texto se escribe en dos capas; se mitiga acortando la capa técnica a dos o tres líneas con la referencia.

| Opción | ux | correct | risk | cost |
|---|---|---|---|---|
| A — Voseo llano con glosario | good | good | mixed | good |
| B — Español neutro formal | mixed | good | good | good |
| **C — Doble capa** | good | good | good | mixed |
| D — Lenguaje jurídico preciso | poor | good | good | good |

Perdieron: **A** queda corto para el operador jurídico; **B** suena distante para quien pide orientación; **D** expulsa al lector no jurídico.

### Medición de visitas (Q11) — respuesta: **A**

Sin rastreadores: solo se cuentan los clics en el enlace de correo y en el botón de WhatsApp. Es lo único compatible con la decisión de no guardar datos de contacto, y cuesta cero. Su eje más débil es ux para la organización: no verá de qué buscador llega la gente ni qué página se lee más.

| Opción | ux | correct | risk | cost |
|---|---|---|---|---|
| **A — Sin rastreadores** | mixed | good | good | good |
| B — Estadísticas del hosting | good | mixed | good | good |
| C — Matomo o Plausible auto-hospedado | good | mixed | good | mixed |
| D — Google Analytics 4 | good | good | poor | good |

Perdieron: **B** y **C** mejoran la medición agregando infraestructura que hay que mantener; **D** entrega a un tercero los datos de navegación de las visitas más sensibles del sitio.

## Elecciones de rutina

- **Organización del contenido (Q4, B):** seis páginas — Inicio, La organización, Qué hacemos, Actualidad, Recursos y Contacto y voluntariado. Cada tema en su propio archivo, mejor índice en buscadores, costo casi nulo.
- **Datos oficiales de la organización (Q6):** placeholder a completar para el nombre legal, el logo, la inscripción CNV, el correo y la jurisdicción.
- **Dominio (Q10, C):** subdominio gratuito del hosting mientras haya placeholder; el dominio propio se agrega el mismo día en que haya nombre.
- **Aviso de urgencias (Q12, A):** se fijó originalmente un aviso fijo en la página de contacto y en el pie, con el 911 y la Línea 144. Decisión posterior del usuario: la tarjeta «¿Es una urgencia?» se eliminó por completo de todas las páginas; el pie ya no muestra números de emergencia ni plazo de respuesta.
- **Contenido de La organización y Qué hacemos (Q13):** placeholder marcado en gris para que se vea qué falta completar.
- **Publicación en Actualidad (Q14, B):** en la entrevista se decidió que el equipo publicara notas en el sitio siguiendo una guía de tres pasos con plantilla. Decisión posterior del usuario: con el foro como espacio real de la comunidad, las secciones «Notas» y «Cómo se publica una nota» se eliminaron de la página junto con la guía `PUBLICAR-NOTA.md` del repositorio; Actualidad queda como directorio de canales (foro, Instagram y WhatsApp).
- **Redes sociales (Q15):** ninguna cuenta que enlazar; no se muestra el bloque de íconos de redes. El sitio queda con correo y WhatsApp como únicos canales.
- **Pantalla chica (celular):** la cabecera baja de 113 px a **59 px**: en pantallas menores de 62 rem aparece un botón «Menú» que abre un panel a todo el ancho con los cinco enlaces en filas de 46 px y el CTA «Sumate» al final. Es JavaScript embebido de unas 20 líneas, sin dependencias externas, con la clase `js` en `<html>` como llave: **si el navegador no ejecuta JavaScript el botón no aparece y la navegación queda visible**, envuelta en dos filas como antes. Ajustes de apoyo, todos verificados entre 320 y 900 px: `scroll-margin-top` distinto con y sin JavaScript para que los anclajes (`#radar`, `#orientacion`) no queden debajo de la cabecera; `viewport-fit=cover` con `env(safe-area-inset-*)` en el margen de las tres envolturas y en el botón flotante; targets táctiles de 44–46 px; `format-detection=telephone=no` para que el «911» y la «Línea 144» del aviso de urgencias no se marquen como teléfonos marcables; `html` con el mismo fondo que `body` para evitar el destello blanco al rebasar el scroll; y los estados `:hover` que alteran fondo o posición desactivados bajo `@media (hover: none)`, porque en táctil se quedarían pegados después del toque. Sin scroll horizontal en ninguna de las 25 mediciones (5 páginas × 5 anchos).

- **Marca en la cabecera y el pie:** el logo circular de la organización (`assets/logo.png`, 256 × 256 px con alfa, 24,8 KB), reducido desde el original de 1230 × 1230 px y 1,49 MB. En las seis cabecuras reemplaza al nombre en texto y se muestra a 44 px bajo la clase `marca--logo`, que oculta el cuadrado ámbar que precede al texto; la cabecera mide 59 px en celular y 69 px en escritorio, sin scroll horizontal. En el pie, el nombre en texto se reemplazó por el mismo logo a 88 px (`.pie-logo`) sobre un pie de dos columnas que pasa a una bajo 40 rem.

## Hechos verificados

- El repositorio está vacío salvo la carpeta `.git`: no hay código existente que conservar ni estilo previo que igualar.
- No hay ninguna herramienta ni dependencia instalada en el proyecto, por lo que la forma elegida (HTML/CSS/JS estático) no requiere instalar nada para verlo ni para publicarlo.

## Riesgos

- **Contenido placeholder:** nombre, correo, WhatsApp, datos CNV y textos de la organización no existen todavía; el sitio se publicaría con marcas visibles de «a completar».
- **Dependencia de una persona:** con sitio estático, cada cambio de texto del sitio pasa por git. La actividad de la comunidad no depende de eso: vive en el foro, que se actualiza solo.
- **Canal de contacto sin respuesta declarada:** si el correo y el WhatsApp no se revisan con la frecuencia prometida, el aviso de plazo de respuesta se convierte en una promesa incumplida.
- **Sin medición:** al no haber rastreadores, la organización no sabrá qué página se lee ni de dónde llega la gente; solo verá clics de correo y WhatsApp.
- **Financiamiento:** sin aportes en línea, la suma de apoyo depende enteramente de canales fuera del sitio.
- **Sensibilidad del tema:** un texto mal redactado sobre falsas denuncias puede leerse como invalidación de una denuncia real; la doble capa con norma citada mitiga, no elimina, ese riesgo.

## Diferidas

No hubo preguntas diferidas. Quedan estos insumos pendientes, y cada uno puede reabrir decisiones ya tomadas:

- Nombre legal, logo, inscripción CNV, correo, número de WhatsApp y jurisdicción → reabren Q6 y Q10 (dominio propio).
- Textos reales de La organización y Qué hacemos → reabren Q13.
- Si algún día se quieren recibir aportes → reabre Q8.
- Si se decide medir visitas → reabre Q11.

## Hilos abertos

- Q8: el bloque de donaciones queda preparado para reactivarse sin rediseñar la página de contacto.
- Q15: si aparece una cuenta activa más adelante, el bloque de redes se agrega en una línea.

## Decisiones posteriores (31 de diciembre de 2026)

Notas que actualizan el registro anterior sin reescribirlo:

- **Nombre único de marca:** el sitio usa solo «Nunca más niños rehenes» como marca y nombre de la comunidad. El nombre anterior de la comunidad se retiró por completo de títulos, copia visible y metaetiquetas de las seis páginas, y no se repite en este registro para evitar que vuelva a introducirse.
- **Instagram fuera por ahora:** no existe ninguna cuenta ni enlace real, así que se quitaron las menciones y la tarjeta de Instagram de Inicio, La organización y Actualidad. Cuando haya una cuenta verificada se vuelve a agregar el enlace (reabre Q15).
- **Sin promesa de plazo:** se eliminó de Contacto la frase «Respondemos en 48 horas», porque el sitio no tiene un mecanismo que garantice ese plazo.
- **Privacidad y clics:** el pie de las seis páginas ya no afirma que se cuenten los clics de correo y WhatsApp. Esa medición nunca se implementó y el sitio sigue sin scripts ni backend; el texto ahora dice «No contamos los clics ni las visitas». Si más adelante se quiere medir esos clics propios, hace falta un contador mínimo (función serverless con almacenamiento) y reabrir Q11.
- **Resumen inicial actualizado:** el primer párrafo se corrigió para reflejar las seis páginas, la ausencia de la tarjeta de urgencias (911/Línea 144) y los datos de contacto ya cargados; el detalle histórico de cada decisión permanece más abajo.
- **Convención de anclas (cierre del hallazgo 7):** en la propia página el enlace usa solo el hash (`#voluntariado`, `#orientacion`); entre páginas usa `pagina.html#ancla`. Por eso el CTA «Sumate» y el botón flotante de Contacto cambian el `href` respecto a las demás páginas: es intencional y evita recargar la página. La duplicación de cabecera, pie y script entre las seis páginas es el costo asumido de no usar build ni dependencias.

- **Cierre del único marcador «Pendiente» visible (31 de diciembre, más tarde):** el párrafo interno de `que-hacemos.html` sobre plazos, requisitos y límites se reemplazó por una capa llana —«Cómo funciona la consulta»: tiempos sin promesa de plazo fijo (voluntariado), inicio por WhatsApp o correo con un resumen mínimo, y límites del acompañamiento (no es estudio jurídico, no hay representación ni resultado garantizado, no es guardia 24 h)— construida solo con afirmaciones ya presentes en el sitio; la nota técnica conserva el límite legal y la derivación. Los datos operativos reales (tiempo efectivo de respuesta, requisitos documentales y cobertura territorial) siguen pendientes: cuando existan deben precisar o reemplazar esa capa genérica, por lo que permanece abierta la diferida de textos reales de Qué hacemos. En el mismo cambio se actualizaron `actions/checkout@v4` → `@v7` y `actions/setup-node@v4` → `@v7` en el workflow para eliminar el aviso de deprecación de Node 20.

### Pasada de compartir, buscadores e iconos (31 de diciembre de 2026, más tarde)

Trabajo de lanzamiento posterior al deploy, sin cambiar contenido ni línea visual:

- **Tarjeta social:** se crea `assets/og.jpg` (1200×630) desde `docs/og-template.html`, que replica paleta y tipografías y usa el logo existente. Las seis páginas ganan un bloque `canonical` + Open Graph + Twitter Card con URL absoluta al alias de producción. La generación queda automatizada en `docs/generar-og.py` (Chrome headless + Pillow); la tarjeta es un artefacto estático y no se agregan scripts ni imágenes de terceros en runtime.
- **Iconos y manifest:** se derivan `favicon.ico`, `assets/icon-192.png`, `icon-512.png`, `icon-maskable-512.png` y `apple-touch-icon.png` con `docs/generar-iconos.py` (Pillow), sobre el fondo `#08142b` y con el logo dentro de la zona segura de recorte. `site.webmanifest` usa `start_url` y rutas de iconos relativas para no romper si el sitio se sirve en un subdirectorio.
- **Buscadores:** `robots.txt` (permite todo y apunta al sitemap) y `sitemap.xml` con las seis páginas y `lastmod` 2026-12-31.
- **404 propia:** `404.html` replica cabecera, pie, menú y CTA flotante, con `noindex, follow` y accesos a Inicio, Recursos, Orientación y el resto de las secciones. En Vercel se sirve sola con estado 404; con el servidor local de Python hay que pedir `/404.html` para previsualizarla.
- **URL base:** etiquetas canónicas/OG, sitemap y robots usan el dominio de Vercel. Un futuro dominio propio obliga a actualizar esas URLs; el cambio queda anotado en el README.
