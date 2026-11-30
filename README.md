# Estrellas de La Serena · web (caso práctico, fase 1)

Web estática de 16 páginas, lista para GitHub Pages.

## Publicar en GitHub Pages
1. Crea un repositorio público llamado `estrellas-de-la-serena` en tu cuenta.
2. Sube todo el contenido de esta carpeta a la raíz del repositorio (no subas la carpeta entera, sino lo que hay dentro).
3. En Settings → Pages, elige "Deploy from a branch", rama `main`, carpeta `/ (root)`.
4. La web quedará en https://evagr11.github.io/estrellas-de-la-serena/

Si usas otro nombre de repositorio, cambia `BASE` en `build.py` y ejecuta `python build.py`. Así se regeneran las URL canónicas, el sitemap y robots.txt.

## Pasar Lighthouse
Abre la web publicada en Chrome, pulsa F12, ve a la pestaña Lighthouse y analiza en modo Móvil y Escritorio.
Hazlo en una ventana de incógnito para que las extensiones no bajen la puntuación.

## Qué incluye para SEO y rendimiento
- Cada página tiene su propio title, meta description, canonical y etiquetas Open Graph.
- Datos estructurados Schema.org: LocalBusiness, TouristTrip con Offer, FAQPage y BreadcrumbList.
- sitemap.xml, robots.txt, página 404 y hreflang es/en.
- Las imágenes llevan srcset, width y height, y carga diferida (lazy). La del hero se precarga.
- CSS y JS en archivos externos; los scripts se cargan con defer.
- El mapa de Google solo se carga al pulsar (sin cookies de terceros al entrar).
- Accesibilidad: un único h1 por página, enlace "saltar al contenido", aria-labels y contraste revisado.

## Versión comentada para la defensa
La carpeta `defensa/` es la misma web con botones dorados «?» encima de cada componente importante. Cada botón explica la decisión, su porqué y su prueba (ficha o tabla de competencia).
Se abre en https://evagr11.github.io/estrellas-de-la-serena/defensa/
Lleva `noindex` y canonical a la web limpia, así que Google no la mostrará ni la verá como contenido duplicado.
Los textos de las notas están en `assets/js/porque.js`.
