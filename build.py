#!/usr/bin/env python3
"""Genera las páginas estáticas de Estrellas de La Serena (cabecera, pie y SEO comunes)."""
import json, os, datetime

BASE = "https://evagr11.github.io/estrellas-de-la-serena/"
OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date(2026, 11, 27).isoformat()
EMAIL = "hola@estrellasdelaserena.es"
PHONE = "+34 600 000 000"

PH = {  # fotografías de Unsplash (licencia Unsplash)
    "hero": "photo-1682964895775-b96b6e8e95eb",
    "obs": "photo-1609000142140-fb449c139c82",
    "ruta": "photo-1703904836184-0ce0d10d2fd0",
    "cena": "photo-1574482211311-45a2169db57c",
    "guia": "photo-1717228359912-e2f6401df18f",
    "grupo": "photo-1676480239187-f89d4f1bda1d",
    "cielo": "photo-1724311384649-aa2894de7315",
}

def u(pid, w, h):
    return f"https://images.unsplash.com/{pid}?auto=format&amp;fit=crop&amp;w={w}&amp;h={h}&amp;q=70"

def img(key, alt, w, h, sizes, cls="", eager=False, widths=(480, 800, 1200)):
    ratio = h / w
    srcset = ", ".join(f"{u(PH[key], x, round(x*ratio))} {x}w" for x in widths)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{u(PH[key], w, h)}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}>'

def bg(key, alt=""):
    return img(key, alt, 1600, 900, "100vw", "hero-img", eager=True, widths=(640, 1024, 1600, 2000))

NAV = [("experiencias.html", "Experiencias"), ("reservar.html", "Calendario"), ("grupos-y-empresas.html", "Grupos"),
       ("como-llegar.html", "Rutas"), ("regalos.html", "Regalos"), ("preguntas-frecuentes.html", "FAQ"), ("contacto.html", "Contacto")]

LOGO = '<svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><circle cx="20" cy="20" r="19" fill="none" stroke="#fff" stroke-width=".8"/><path d="M2 26h36" stroke="#c9a45c" stroke-width=".9"/><path d="M20 8l1.3 4.7L26 14l-4.7 1.3L20 20l-1.3-4.7L14 14l4.7-1.3z" fill="#c9a45c"/></svg>'

ORG = {"@type": ["LocalBusiness", "TouristAttraction"], "@id": BASE + "#negocio", "name": "Estrellas de La Serena",
       "description": "Observación de estrellas guiada, rutas nocturnas y cenas en el campo en la comarca de La Serena (Badajoz).",
       "url": BASE, "email": EMAIL, "telephone": PHONE, "image": u(PH["hero"], 1200, 630).replace("&amp;", "&"),
       "priceRange": "25 €–60 €", "areaServed": "Comarca de La Serena, Extremadura",
       "address": {"@type": "PostalAddress", "addressLocality": "Benquerencia de la Serena", "addressRegion": "Badajoz", "addressCountry": "ES"},
       "knowsLanguage": ["es", "en"]}

def page(slug, title, desc, body, *, over=False, crumbs=None, schema=None, extra_head="", scripts=("main.js",), lang="es", alt=None, og_img="hero", preload=None):
    url = BASE + ("" if slug == "index.html" else slug)
    graph = [ORG]
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE}]
        for i, (name, href) in enumerate(crumbs, start=2):
            items.append({"@type": "ListItem", "position": i, "name": name, "item": BASE + href})
        graph.append({"@type": "BreadcrumbList", "itemListElement": items})
    if schema:
        graph.extend(schema)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    hreflang = ""
    if alt:
        hreflang = f'<link rel="alternate" hreflang="es" href="{BASE}"><link rel="alternate" hreflang="en" href="{BASE}en.html"><link rel="alternate" hreflang="x-default" href="{BASE}">'
    pre = f'<link rel="preload" as="image" imagesrcset="{preload}" imagesizes="100vw" fetchpriority="high">' if preload else ""
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == slug else ""}>{t}</a></li>' for h, t in NAV)
    header_cls = "header is-over" if over else "header"
    body_cls = "has-top" if (over or body.lstrip().startswith('<section class="banner"')) else "no-top"
    js = "".join(f'<script src="assets/js/{s}" defer></script>' for s in ("datos.js",) + tuple(x for x in scripts if x != "datos.js") + ("faq-data.js", "asistente.js", "pro.js"))
    return f"""<!DOCTYPE html>
<html lang="{lang}" data-lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add("js")</script>
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{hreflang}
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#0f1630">
<meta property="og:type" content="website">
<meta property="og:locale" content="{'es_ES' if lang == 'es' else 'en_GB'}">
<meta property="og:site_name" content="Estrellas de La Serena">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{u(PH[og_img], 1200, 630)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{pre}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&amp;family=Jost:wght@300;400;500&amp;display=swap">
<link rel="stylesheet" href="assets/css/styles.css">
{extra_head}
<script type="application/ld+json">{ld}</script>
</head>
<body class="{body_cls}">
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="{header_cls}" id="header"><div class="container">
  <a class="logo" href="index.html" aria-label="Estrellas de La Serena, inicio">{LOGO}<span><span class="logo-name">Estrellas de La Serena</span><span class="logo-tag">Astroturismo · Extremadura</span></span></a>
  <nav aria-label="Principal"><ul class="menu" id="menu">{nav}</ul></nav>
  <span class="langs"><a href="index.html" lang="es" hreflang="es"{' aria-current="true"' if lang == 'es' else ''}>ES</a><a href="en.html" lang="en" hreflang="en"{' aria-current="true"' if lang == 'en' else ''}>EN</a></span>
  <a class="btn" href="reservar.html">Reservar</a>
  <button class="burger" id="burger" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18" stroke="currentColor" stroke-width="1.5"/></svg></button>
</div></header>
<main id="contenido">
{body}
</main>
<footer class="footer">
  <div class="container cols">
    <div>
      <p class="logo" style="margin-bottom:16px">{LOGO}<span class="logo-name">Estrellas de La Serena</span></p>
      <p>Observación de estrellas guiada en la comarca de La Serena, Badajoz. Grupos pequeños, calendario lunar y cambio de fecha si hay nubes.</p>
    </div>
    <div><h2>Experiencias</h2><ul><li><a href="observacion-de-estrellas.html">Observación de estrellas</a></li><li><a href="ruta-nocturna.html">Ruta nocturna</a></li><li><a href="cena-bajo-las-estrellas.html">Cena bajo las estrellas</a></li><li><a href="grupos-y-empresas.html">Grupos, colegios y mayores</a></li></ul></div>
    <div><h2>Información</h2><ul><li><a href="reservar.html">Calendario y reservas</a></li><li><a href="preguntas-frecuentes.html">Preguntas frecuentes</a></li><li><a href="como-llegar.html">Rutas y cómo llegar</a></li><li><a href="regalos.html">Tarjeta regalo</a></li><li><a href="sobre-nosotros.html">Sobre nosotros</a></li></ul></div>
    <div><h2>Contacto</h2><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:+34600000000">{PHONE}</a></li><li>Benquerencia de la Serena (Badajoz)</li><li><a href="contacto.html">Escríbenos</a></li></ul></div>
  </div>
  <div class="bottom"><div class="container">
    <span>© <span id="year">2026</span> Estrellas de La Serena · Caso práctico de clase: negocio, datos de contacto y reservas ficticios · Fotografías: Unsplash</span>
    <nav aria-label="Legal"><a href="aviso-legal.html">Aviso legal</a><a href="privacidad.html">Privacidad</a><a href="cookies.html">Cookies</a><a href="condiciones-de-reserva.html">Condiciones de reserva</a><a href="panel.html" rel="nofollow">Panel (demo)</a></nav>
  </div></div>
</footer>
{js}
</body>
</html>
"""

def banner(key, eyebrow, h1, text, crumbs):
    cr = '<li><a href="index.html">Inicio</a></li>' + "".join(
        f'<li><a href="{h}">{n}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{n}</li>'
        for i, (n, h) in enumerate(crumbs))
    return f"""<section class="banner">{bg(key)}<div class="container">
<nav aria-label="Ruta de navegación"><ol class="breadcrumb">{cr}</ol></nav>
<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{text}</p></div></section>"""

def preload_for(key):
    return ", ".join(f"{u(PH[key], x, round(x*900/1600))} {x}w" for x in (640, 1024, 1600, 2000))

ICONS = {
    "grupo": '<path d="M9 11.2a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4zM3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M17 11.4a2.4 2.4 0 1 0 0-4.8M15.5 14.2c3 .3 5.5 2.8 5.5 5.8"/>',
    "luna": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
    "nube": '<path d="M7 18h10a4 4 0 0 0 .5-8A6 6 0 0 0 6 11a3.5 3.5 0 0 0 1 7z"/>',
    "idioma": '<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>',
}
def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[k]}</svg>'

EXPS = [
    dict(key="obs", slug="observacion-de-estrellas.html", name="Observación de estrellas", tag="La más reservada", price=35,
         meta=["Al anochecer", "Unas 2 horas", "Hasta 15 personas"],
         short="Constelaciones a simple vista, planetas y cúmulos con telescopio, explicados por Elena.",
         alt="Telescopio en un campo con balas de paja bajo el cielo estrellado"),
    dict(key="ruta", slug="ruta-nocturna.html", name="Ruta nocturna", tag="Familias", price=25,
         meta=["A pie", "Unas 2 horas", "Sin telescopio"],
         short="Un paseo por la llanura con paradas para aprender a orientarte por las estrellas.",
         alt="Dos personas señalando las estrellas en el campo de noche"),
    dict(key="cena", slug="cena-bajo-las-estrellas.html", name="Observación con cena en el campo", tag="4,9 de 5", price=60,
         meta=["Cena + observación", "Unas 3 horas y media", "Hasta 15 por turno"],
         short="Cena con productos de la zona preparada por Miguel y, después, la observación completa.",
         alt="Mesa larga al aire libre bajo los árboles iluminada con guirnaldas"),
]

def card(e, h="h3"):
    meta = "".join(f"<li>{m}</li>" for m in e["meta"][:2])
    return f"""<article class="card"><div class="card-img">{img(e['key'], e['alt'], 600, 450, '(max-width:960px) 100vw, 380px')}<span class="tag">{e['tag']}</span></div>
<div class="card-body"><ul class="meta">{meta}</ul><{h}><a href="{e['slug']}">{e['name']}</a></{h}><p>{e['short']}</p>
<div class="card-foot"><p class="price" style="margin:0">{e['price']} € <small>/ persona</small></p><a class="link" href="{e['slug']}" aria-label="Ver {e['name']}">Ver experiencia</a></div></div></article>"""

FEATURES = f"""<section class="features bg-cream" aria-label="Por qué elegirnos"><div class="container">
<div class="feature">{icon('grupo')}<div><h2 class="h4">Grupos reducidos</h2><p>Nunca más de 15 personas bajo el cielo.</p></div></div>
<div class="feature">{icon('luna')}<div><h2 class="h4">Calendario lunar</h2><p>Sin salidas en luna llena.</p></div></div>
<div class="feature">{icon('nube')}<div><h2 class="h4">¿Nubes? Otra fecha</h2><p>O te devolvemos el 100 %.</p></div></div>
<div class="feature">{icon('idioma')}<div><h2 class="h4">Español e inglés</h2><p>Eliges el idioma al reservar.</p></div></div>
</div></section>"""

CLOUDS = f"""<section class="section photo-band" aria-labelledby="nubes-t">{img('cielo', '', 1600, 900, '100vw', 'hero-img', widths=(640, 1024, 1600))}<div class="container">
<div class="center"><span class="eyebrow">Política de nubes</span><h2 id="nubes-t">Si hay nubes, no salimos</h2></div>
<ol class="steps"><li><span class="n">i.</span><h3>A las 12:00 del día</h3><p>Elena revisa la previsión de nubes para esa noche.</p></li>
<li><span class="n">ii.</span><h3>Te avisamos antes de las 14:00</h3><p>Si se anula, recibes un correo a tiempo de cambiar tus planes.</p></li>
<li><span class="n">iii.</span><h3>Tú eliges</h3><p>Otra noche sin coste, con un clic desde el correo de aviso, o la devolución del 100 % del importe.</p></li></ol></div></section>"""

CTA = """<section class="section bg-night cta"><div class="container"><h2>La próxima noche sin luna te espera</h2>
<p class="lead">Mira las fechas doradas del calendario: son las de cielo más oscuro.</p><a class="btn" href="reservar.html">Ver calendario</a></div></section>"""

FAQ = [
    ("Antes de reservar", [
        ("¿Qué pasa si está nublado?", "Elena revisa la previsión a las 12:00 del mismo día. Si se anula, te avisamos antes de las 14:00 y eliges otra fecha sin coste o la devolución completa."),
        ("¿Por qué no hay salidas en luna llena?", "Con luna llena el cielo se ilumina tanto que apenas se ven estrellas débiles ni la Vía Láctea. Preferimos no venderte una noche que no merece la pena."),
        ("¿Qué noches son mejores?", "Las marcadas en dorado en el calendario, cerca de la luna nueva. Entre semana además hay menos gente."),
        ("¿Hay que pagar por adelantado?", "En esta web la reserva y el pago son simulados: es un caso práctico de clase."),
    ]),
    ("Grupos, niños e idiomas", [
        ("¿Hacéis salidas para grupos y empresas?", "Sí. Hasta 15 personas en una salida; de 16 a 30, en dos turnos con cena: mientras un grupo cena, el otro observa."),
        ("¿Pueden venir niños?", "Sí, siempre con un adulto. La ruta nocturna es la que mejor les va porque caminan y no esperan turno en el telescopio."),
        ("¿Hacéis salidas para colegios o asociaciones de mayores?", "Sí, entre semana. Para colegios e institutos, con material para el profesorado; para mayores, en la finca, donde se llega en coche hasta el sitio. Pide presupuesto en Grupos."),
        ("¿Se hace en inglés?", "Sí. Al reservar eliges el idioma y Elena guía la salida en español o en inglés."),
    ]),
    ("El día de la salida", [
        ("¿Cómo llego al punto de encuentro?", "En coche. Tenemos tres puntos fijos: el castillo de Benquerencia de la Serena, la orilla del embalse de La Serena (en verano) y la finca de las cenas, junto a Castuera. El tuyo, con foto y enlace a Google Maps, va en el correo de confirmación."),
        ("¿Siempre es en el mismo sitio?", "Cada experiencia tiene su punto, y solo cambia por temporada: en julio, agosto y septiembre la observación se hace en el embalse, para ver las Perseidas junto al agua. Así, si repites, conoces otro paisaje."),
        ("¿Qué tengo que llevar?", "Ropa de abrigo (por la noche refresca incluso en verano), calzado cómodo y agua. El telescopio, los prismáticos, las mantas y una linterna roja los ponemos nosotros. Mejor no traer linternas blancas: deslumbran al grupo."),
        ("¿Puedo hacer fotos?", "Sí. Si traes trípode, Elena te ayuda a hacer una foto del cielo con tu cámara o tu móvil."),
    ]),
]

def faq_html(groups, headings=True):
    out = []
    for g, qs in groups:
        if headings:
            out.append(f"<h2>{g}</h2>")
        out += [f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qs]
    return "\n".join(out)

def faq_schema(groups):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, qs in groups for q, a in qs]}

MATERIAL = """<div class="twocol"><div><h2>Lo ponemos nosotros</h2><ul><li>Telescopio y prismáticos para compartir</li><li>Esterillas y mantas para tumbarse</li><li>Una linterna de luz roja en préstamo</li><li>Guía en español o inglés</li>{extra}</ul></div><div><h2>Lo traes tú</h2><ul><li>Ropa de abrigo: por la noche refresca, también en verano</li><li>Calzado cerrado y cómodo</li><li>Agua</li><li>Trípode, si quieres hacer fotos del cielo</li></ul><p style="font-size:15px;color:var(--mute)"><b>Mejor no:</b> linternas blancas ni el flash del móvil. Deslumbran a todo el grupo y los ojos tardan un buen rato en volver a ver en la oscuridad.</p></div></div>"""

MARQ_ITEMS = ["Nunca más de 15 personas", "Sin luna llena", "Si hay nubes, otra fecha", "Español e inglés", "La Serena · Badajoz", "Cenas con producto de la comarca"]
STAR = '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M10 1l1.8 7.2L19 10l-7.2 1.8L10 19l-1.8-7.2L1 10l7.2-1.8z"/></svg>'
_mq = "".join(f"<span>{t}</span>{STAR}" for t in MARQ_ITEMS)
MARQUEE = f"""<div class="marquee" id="marquee"><div class="marquee-track"><p>{_mq}</p><p aria-hidden="true">{_mq}</p></div></div>"""

def _ring():
    import math
    ticks = []
    for i in range(72):
        a = math.radians(i * 5); r1 = 292; r2 = 300 if i % 6 else 308
        ticks.append(f'<line x1="{320+r1*math.cos(a):.1f}" y1="{320+r1*math.sin(a):.1f}" x2="{320+r2*math.cos(a):.1f}" y2="{320+r2*math.sin(a):.1f}"/>')
    words = " ✦ ".join(["OBSERVACIÓN", "RUTA NOCTURNA", "CENA BAJO LAS ESTRELLAS", "SIN LUNA LLENA", "LA SERENA"]) + " ✦"
    return f"""<svg class="dial" viewBox="0 0 640 640" aria-hidden="true" focusable="false"><defs><path id="dialp" d="M320,320 m-272,0 a272,272 0 1,1 544,0 a272,272 0 1,1 -544,0"/></defs>
<circle cx="320" cy="320" r="314" fill="none"/><circle cx="320" cy="320" r="252" fill="none"/><g class="ticks">{''.join(ticks)}</g>
<text><textPath href="#dialp" textLength="1700">{words}</textPath></text></svg>"""

def _step(i, e):
    meta = "".join(f"<li>{m}</li>" for m in e["meta"])
    on = " on" if i == 0 else ""
    return f"""<li class="story-step{on}" data-step="{i}"><div class="story-mimg">{img(e['key'], e['alt'], 640, 640, '90vw')}</div>
<p class="story-n"><span>0{i+1}</span> / 03 <span class="tag">{e['tag']}</span></p>
<h3><a href="{e['slug']}">{e['name']}</a></h3><p class="story-txt">{e['short']}</p><ul class="meta">{meta}</ul>
<div class="story-foot"><p class="price">{e['price']} € <small>/ persona</small></p><a class="btn" href="{e['slug']}">Ver experiencia</a></div></li>"""

STORY = f"""<section class="story" id="experiencias" aria-labelledby="exp-t"><div class="story-pin"><div class="container story-grid">
<div class="story-text"><span class="eyebrow">Experiencias</span><h2 id="exp-t">Tres maneras de <em>mirar arriba</em></h2>
<div class="story-bar" aria-hidden="true"><i></i></div>
<ol class="story-steps">{''.join(_step(i, e) for i, e in enumerate(EXPS))}</ol>
<p class="story-more"><a class="link" href="experiencias.html">Comparar las tres experiencias</a></p></div>
<div class="story-visual" aria-hidden="true">{_ring()}<div class="plate">{''.join(img(e['key'], '', 640, 640, '(max-width:900px) 0px, 520px', 'on' if i == 0 else '') for i, e in enumerate(EXPS))}</div><span class="story-star">{STAR}</span></div>
</div></div></section>"""

STATEMENT = """<section class="statement" aria-label="La promesa"><div class="container narrow">
<p class="fill">«Prefiero cancelar a engañar». Por eso solo salimos cuando el cielo <em>merece la pena</em>.</p>
<p class="statement-who">Elena, guía de Estrellas de La Serena</p></div></section>"""

HANG_CARDS = [
    ("cream", "-3deg", "Colegios e institutos", "Salida didáctica al cielo", "Entre semana y en invierno, cuando anochece pronto, con ficha para clase.", "grupos-y-empresas.html#colegios"),
    ("night", "2.5deg", "Asociaciones de mayores", "Estrellas sin caminar", "En la finca, donde se llega en coche hasta el sitio, con sillas.", "grupos-y-empresas.html#mayores"),
    ("gold", "-2deg", "Empresas", "Una noche de equipo", "Hasta 30 personas en dos turnos: unos cenan mientras otros observan.", "grupos-y-empresas.html"),
    ("cream", "3deg", "Regalos", "Tarjeta regalo con fecha abierta", "Quien la recibe elige su noche sin luna. Válida 12 meses.", "regalos.html"),
]
HANG = f"""<section class="section hang-sec"><div class="container"><div class="center"><span class="eyebrow">Más formas de mirar arriba</span><h2>No solo para <em>parejas</em></h2></div>
<div class="hang-wrap"><svg class="hang-line" viewBox="0 0 1200 80" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M0 10 Q600 90 1200 10"/></svg>
<ul class="hang">{''.join(f'<li class="hcard hc-{c}" style="--r:{r};--i:{i}"><span class="clip" aria-hidden="true"></span><span class="eyebrow">{ey}</span><h3><a href="{h}">{t}</a></h3><p>{d}</p><span class="go" aria-hidden="true">→</span></li>' for i, (c, r, ey, t, d, h) in enumerate(HANG_CARDS))}</ul></div></div></section>"""

pages = {}

# ---------- INICIO ----------
pages["index.html"] = page("index.html",
    "Ver estrellas en Extremadura · Estrellas de La Serena",
    "Astroturismo en Extremadura: ver estrellas con guía en La Serena (Badajoz), con cena o con niños, en español o inglés. Sin luna llena y con cambio de fecha si hay nubes.",
    f"""<section class="hero">{bg('hero', '')}<div class="glow" aria-hidden="true"></div><div class="container"><div class="hero-text">
<span class="eyebrow">Astroturismo en Extremadura</span>
<h1>Ver estrellas en <em>La Serena</em>, Extremadura</h1>
<p class="lead">Observación de estrellas guiada en grupos pequeños, lejos de la luz de las ciudades. Solo salimos cuando el cielo merece la pena.</p>
<div class="actions"><a class="btn" href="reservar.html">Ver fechas disponibles</a><a class="btn btn-outline" href="experiencias.html">Nuestras experiencias</a></div>
<ul class="stats"><li><b>15</b><span>personas máx.</span></li><li><b>ES · EN</b><span>guía bilingüe</span></li><li><b>4,9</b><span>en salidas con cena</span></li></ul>
</div></div><a class="scroll-cue" href="#marquee" aria-label="Bajar"><span></span></a></section>
{MARQUEE}
{FEATURES}
{STORY}
{STATEMENT}
<section class="section" style="padding-top:clamp(40px,6vw,80px)"><div class="container split">
<div class="frame">{img('guia', 'Telescopio en un trípode bajo la Vía Láctea', 600, 750, '(max-width:900px) 100vw, 560px')}</div>
<div><span class="eyebrow">Quiénes somos</span><h2>Preferimos cancelar a <em>enseñarte un cielo tapado</em></h2>
<p>Somos Elena y Miguel. Elena es guía de astronomía y Miguel organiza las cenas en el campo con productores de La Serena, una de las llanuras más abiertas de Extremadura, donde el cielo llega hasta el horizonte.</p>
<ul class="ticks"><li><span><b>Grupos pequeños.</b> Todos miran por el telescopio con calma.</span></li><li><span><b>Noches elegidas.</b> Seguimos el calendario de la luna.</span></li><li><span><b>Producto local.</b> Las cenas son de productores de la comarca.</span></li></ul>
<a class="btn btn-dark" href="sobre-nosotros.html">Conócenos</a></div></div></section>
{CLOUDS}
<section class="section bg-cream"><div class="container split">
<div><span class="eyebrow">Grupos y empresas</span><h2>¿Sois más de 15? <em>Dos turnos</em></h2>
<p>Para que todo el mundo mire con calma, nunca hay más de 15 personas observando a la vez. De 16 a 30, un turno cena mientras el otro observa, y después cambiáis.</p>
<a class="btn btn-dark" href="grupos-y-empresas.html">Ver propuesta para grupos</a></div>
<div class="frame">{img('grupo', 'Grupo de personas bajo el cielo estrellado en lo alto de una colina', 600, 750, '(max-width:900px) 100vw, 560px')}</div></div></section>
{HANG}
<section class="section"><div class="container"><div class="center"><span class="eyebrow">Preguntas frecuentes</span><h2>Lo que más nos preguntáis</h2><hr class="divider"></div>
<div class="faq">{faq_html([(None, FAQ[0][1][:2] + FAQ[1][1][:2] + FAQ[2][1][:1])], headings=False)}</div>
<p class="center" style="margin-top:30px"><a class="link" href="preguntas-frecuentes.html">Ver todas las preguntas</a></p></div></section>
{CTA}""", over=True, alt=True, preload=preload_for("hero"),
    schema=[{"@type": "WebSite", "name": "Estrellas de La Serena", "url": BASE, "inLanguage": "es"}])

# ---------- EXPERIENCIAS ----------
rows = "".join(f"<tr><th scope='row'><a href='{e['slug']}'>{e['name']}</a></th><td>{e['price']} €</td><td>{e['meta'][1]}</td><td>{e['meta'][2] if len(e['meta'])>2 else ''}</td></tr>" for e in EXPS)
pages["experiencias.html"] = page("experiencias.html",
    "Experiencias de astroturismo en La Serena · Estrellas de La Serena",
    "Observación de estrellas (35 €), ruta nocturna (25 €) y observación con cena en el campo (60 €) en La Serena, Badajoz. Compara duración, grupo y precio.",
    banner("obs", "Experiencias", "Nuestras experiencias", "Tres formas de vivir el cielo de La Serena, todas en grupos de 15 personas como máximo.", [("Experiencias", "experiencias.html")]) +
    f"""<section class="section"><div class="container"><div class="cards" style="margin-top:0">{''.join(card(e, 'h2') for e in EXPS)}</div></div></section>
<section class="section bg-cream"><div class="container narrow"><h2 class="center">Compara las experiencias</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Experiencia</th><th scope="col">Precio por persona</th><th scope="col">Duración aproximada</th><th scope="col">Detalle</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="center" style="margin-top:30px"><a class="btn btn-dark" href="reservar.html">Ver noches disponibles</a></p></div></section>{CLOUDS}""",
    crumbs=[("Experiencias", "experiencias.html")], og_img="obs", preload=preload_for("obs"))

# ---------- FICHAS DE EXPERIENCIA ----------
DETAIL = {
    "obs": dict(h1="Observación de estrellas con telescopio en Extremadura", intro="La experiencia más reservada: dos horas bajo uno de los cielos más oscuros de Extremadura, con telescopio y explicación de Elena.",
        body="""<h2>Qué vas a ver</h2><p>Empezamos a simple vista: aprendes a reconocer las constelaciones de la estación y a orientarte con la Estrella Polar. Después pasamos al telescopio para ver planetas, cúmulos de estrellas y, en las mejores noches, alguna galaxia.</p>
<h2>Cómo es la noche</h2><ol class="timeline"><li><b>Llegada al punto de encuentro</b>20 minutos antes de la puesta de sol, para aparcar y acostumbrar la vista.</li><li><b>Cielo a simple vista</b>Constelaciones, estrellas principales y leyendas del cielo.</li><li><b>Telescopio</b>Planetas, cúmulos y nebulosas según la época del año.</li><li><b>Preguntas y fotos</b>Si traes trípode, te ayudamos con la foto del cielo.</li></ol>
<h2>Dónde</h2><p>De octubre a junio, en el castillo de Benquerencia de la Serena. En julio, agosto y septiembre, en la orilla del embalse de La Serena, para las Perseidas. Mira <a href="como-llegar.html">las rutas y cómo llegar</a>.</p>""" + MATERIAL.format(extra=""),
        gal=("guia", "cielo")),
    "ruta": dict(h1="Ruta nocturna para ver estrellas con niños", intro="Un paseo a pie por La Serena, sin telescopio, aprendiendo a orientarte por las estrellas. La opción preferida por las familias.",
        body="""<h2>Cómo es la ruta</h2><p>Caminamos por caminos llanos y sin dificultad, con paradas para mirar el cielo a simple vista. Es una forma tranquila de conocer las constelaciones y entender por qué La Serena tiene un cielo tan oscuro.</p>
<ol class="timeline"><li><b>Punto de encuentro</b>En el pueblo de Benquerencia de la Serena, al pie del sendero.</li><li><b>Primer tramo al atardecer</b>Vemos aparecer las primeras estrellas y los planetas.</li><li><b>Paradas de observación</b>Constelaciones, Vía Láctea y cómo orientarse sin brújula.</li><li><b>Vuelta</b>Regreso al punto de encuentro con luz roja para no deslumbrar.</li></ol>
<h2>El recorrido</h2><p>Sendero fácil desde Benquerencia de la Serena hasta el castillo y el mirador de Puerto Ancho: unos 5,6 km ida y vuelta y unos 80 m de subida. Apto para niños que caminan solos; no apto para carritos ni sillas de ruedas.</p><h2>Para quién</h2><ul><li>Familias con niños (siempre con un adulto)</li><li>Quien prefiere moverse a estar quieto</li><li>Grupos de amigos</li></ul>""" + MATERIAL.format(extra="<li>El pasaporte de las tres rutas para los niños</li>"),
        gal=("grupo", "hero")),
    "cena": dict(h1="Cena bajo las estrellas en La Serena", intro="Cena con productos de la comarca preparada por Miguel y, después, la observación completa. La experiencia mejor valorada.",
        body="""<h2>La cena</h2><p>Miguel prepara una cena de temporada con productos de productores de La Serena: quesos, embutidos, aceite y vino de la zona. Cenamos al aire libre mientras anochece.</p>
<h2>Cómo es la noche</h2><ol class="timeline"><li><b>Llegada y cena</b>Al atardecer, en mesa larga al aire libre.</li><li><b>Observación a simple vista</b>Cuando ya es de noche cerrada.</li><li><b>Telescopio</b>Planetas, cúmulos y nebulosas.</li></ol>
<h2>Dónde</h2><p>En una finca de dehesa junto a Castuera, todo el año. Se llega en coche hasta la mesa: es la experiencia más cómoda para personas mayores. Mira <a href="como-llegar.html">cómo llegar</a>.</p><h2>Grupos</h2><ul><li>Hasta 15 personas por turno</li><li>De 16 a 30, en dos turnos: unos cenan y otros observan</li></ul>""" + MATERIAL.format(extra="<li>Cena con productos de la comarca y bebida</li>"),
        gal=("cielo", "guia")),
}
for e in EXPS:
    d = DETAIL[e["key"]]
    g1, g2 = d["gal"]
    schema = [{"@type": "TouristTrip", "name": e["name"], "description": d["intro"], "url": BASE + e["slug"],
               "touristType": ["Astroturismo", "Familias", "Parejas"], "provider": {"@id": BASE + "#negocio"},
               "offers": {"@type": "Offer", "price": str(e["price"]), "priceCurrency": "EUR", "url": BASE + "reservar.html?exp=" + e["key"], "availability": "https://schema.org/InStock"}}]
    gallery = f"""<div class="gallery">{img(e['key'], e['alt'], 800, 600, '(max-width:640px) 100vw, 520px')}{img(g1, '', 600, 400, '(max-width:640px) 100vw, 260px')}{img(g2, '', 600, 400, '(max-width:640px) 100vw, 260px')}</div>"""
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in [("Duración", e["meta"][1]), ("Grupo", "Hasta 15 personas"), ("Idioma", "Español o inglés"), ("Punto de encuentro", {"obs": "Castillo de Benquerencia (embalse en verano)", "ruta": "Benquerencia de la Serena", "cena": "Finca junto a Castuera"}[e["key"]])])
    SEO_T = {"obs": "Observación de estrellas en Extremadura con telescopio (35 €)", "ruta": "Ver estrellas con niños en Extremadura: ruta nocturna (25 €)", "cena": "Cena bajo las estrellas en Extremadura (60 €)"}
    pages[e["slug"]] = page(e["slug"], f"{SEO_T[e['key']]} · Estrellas de La Serena",
        f"{d['intro']} {e['price']} € por persona. Reserva online con calendario lunar y cambio de fecha si hay nubes.",
        banner(e["key"], "Experiencia", d["h1"], d["intro"], [("Experiencias", "experiencias.html"), (e["name"], e["slug"])]) +
        f"""<section class="section"><div class="container detail"><div class="prose">{gallery}{d['body']}</div>
<aside class="aside-box" aria-label="Reserva"><span class="eyebrow">Desde</span><p class="price">{e['price']} € <small>/ persona</small></p><dl>{dl}</dl>
<a class="btn" href="reservar.html?exp={e['key']}">Elegir fecha</a><p style="font-size:13px;color:var(--mute);margin:14px 0 0">Si hay nubes, cambias de fecha o te devolvemos el dinero.</p></aside></div></section>
<section class="section bg-cream"><div class="container"><div class="center"><span class="eyebrow">También te puede interesar</span><h2>Otras experiencias</h2></div>
<div class="cards">{''.join(card(x) for x in EXPS if x is not e)}</div></div></section>""",
        crumbs=[("Experiencias", "experiencias.html"), (e["name"], e["slug"])], schema=schema, og_img=e["key"], preload=preload_for(e["key"]))

# ---------- RESERVAR ----------
pages["reservar.html"] = page("reservar.html",
    "Calendario lunar y reservas · Estrellas de La Serena",
    "Elige tu noche en el calendario lunar: sin salidas en luna llena y con las noches de cielo más oscuro marcadas. Reserva sin registrarte, en español o inglés.",
    banner("cielo", "Reservas", "Elige tu noche", "El calendario sigue a la luna. En luna llena no salimos; las noches en dorado son las de cielo más oscuro.", [("Reservar", "reservar.html")]) +
    """<section class="section bg-night"><div class="container">
<div class="lang" role="group" aria-label="Idioma / Language" style="justify-content:flex-end;margin-bottom:20px"><button type="button" data-set="es" aria-pressed="true">ES</button><button type="button" data-set="en" aria-pressed="false">EN</button></div>
<div class="bookgrid">
<div class="panel"><div class="calhead"><button type="button" id="prev" aria-label="Mes anterior">‹</button><h2 id="month" aria-live="polite">Calendario</h2><button type="button" id="next" aria-label="Mes siguiente">›</button></div>
<div class="cal" id="cal"></div>
<ul class="legend"><li><i style="border-color:#c9a45c;background:rgba(201,164,92,.15)"></i><span class="es">Cielo más oscuro</span><span class="en">Darkest sky</span></li><li><i style="border-color:#69709a;border-style:dashed"></i><span class="es">Luna llena: sin salidas</span><span class="en">Full moon: no trips</span></li><li><i style="border-color:#c9a45c;background:#c9a45c"></i><span class="es">Tu noche</span><span class="en">Your night</span></li></ul></div>
<div class="panel" id="bookpanel"><form id="form" class="form" novalidate>
<label for="exp"><span class="es">Experiencia</span><span class="en">Experience</span></label><select id="exp"></select>
<label for="date"><span class="es">Noche</span><span class="en">Night</span></label><input id="date" readonly>
<label for="ppl"><span class="es">Personas (1–15)</span><span class="en">People (1–15)</span></label><input id="ppl" type="number" min="1" max="15" value="2" inputmode="numeric">
<label for="lng"><span class="es">Idioma de la salida</span><span class="en">Tour language</span></label><select id="lng"><option value="es">Español</option><option value="en">English</option></select>
<label for="nom"><span class="es">Nombre</span><span class="en">Name</span></label><input id="nom" autocomplete="name">
<label for="mail"><span class="es">Correo electrónico</span><span class="en">Email</span></label><input id="mail" type="email" autocomplete="email">
<div class="check"><input type="checkbox" id="priv"><label for="priv" style="all:unset"><span class="es">He leído la <a href="privacidad.html">política de privacidad</a> y las <a href="condiciones-de-reserva.html">condiciones de reserva</a>. Usamos tu nombre y correo solo para esta reserva.</span><span class="en">I have read the <a href="privacidad.html">privacy policy</a> and the <a href="condiciones-de-reserva.html">booking conditions</a>. We only use your name and email for this booking.</span></label></div>
<div class="total"><span>Total</span><b id="total">70 €</b></div>
<p class="err" id="err" role="alert"></p>
<button class="btn" type="submit" style="width:100%"><span class="es">Reservar sin registrarme</span><span class="en">Book without an account</span></button>
</form></div></div>
<form id="cancel-form" class="panel form" style="margin-top:28px" novalidate><h2 style="font-size:28px;margin:0 0 8px"><span class="es">¿Ya tienes reserva? Anúlala con tu código</span><span class="en">Already booked? Cancel with your code</span></h2>
<label for="cancel-code"><span class="es">Código de reserva</span><span class="en">Booking code</span></label><input id="cancel-code" placeholder="ESL-XXXXX" autocomplete="off">
<button class="btn btn-outline" type="submit"><span class="es">Anular reserva</span><span class="en">Cancel booking</span></button>
<p id="cancel-msg" role="status" style="margin:12px 0 0"></p></form></div></section>""" + CLOUDS,
    crumbs=[("Reservar", "reservar.html")], scripts=("main.js", "datos.js", "reservar.js"), og_img="cielo", preload=preload_for("cielo"))

# ---------- GRUPOS ----------
pages["grupos-y-empresas.html"] = page("grupos-y-empresas.html",
    "Excursiones para ver estrellas: empresas, colegios y mayores · Estrellas de La Serena",
    "Salidas para ver estrellas en Extremadura para empresas, colegios, institutos y asociaciones de mayores, entre semana y en dos turnos de hasta 15 personas.",
    banner("grupo", "Grupos", "Una noche de estrellas para tu grupo", "Empresas, colegios e institutos y asociaciones de mayores: hasta 30 personas, entre semana y en dos turnos.", [("Grupos", "grupos-y-empresas.html")]) +
    """<section class="section bg-cream"><div class="container"><div class="cards" style="margin-top:0">
<article class="card"><div class="card-body"><span class="eyebrow">Empresas</span><h2 style="font-size:30px">Noches de empresa entre semana</h2><p>Cena con productos de la comarca y observación en dos turnos. Una cena de empresa que nadie ha hecho antes.</p></div></article>
<article class="card" id="colegios"><div class="card-body"><span class="eyebrow">Colegios e institutos</span><h2 style="font-size:30px">Salida didáctica al cielo</h2><p>Entre semana y en invierno, cuando anochece pronto. Constelaciones, Luna y planetas con telescopio, y una ficha para trabajar en clase antes y después.</p></div></article>
<article class="card" id="mayores"><div class="card-body"><span class="eyebrow">Asociaciones de mayores</span><h2 style="font-size:30px">Estrellas sin caminar</h2><p>En la finca, donde se llega en coche hasta el sitio, con sillas y una sesión más corta. Lo organizamos por teléfono con la asociación.</p></div></article>
</div></div></section>""" +
    f"""<section class="section"><div class="container split top">
<div class="prose"><h2>Noches de empresa entre semana</h2><p>De lunes a jueves reservamos noches para grupos y empresas, con más fechas disponibles que el fin de semana.</p><h2>Por qué en dos turnos</h2><p>Para que todo el mundo mire por el telescopio con calma, nunca hay más de 15 personas observando a la vez. Con grupos de 16 a 30 personas os dividimos en dos turnos: mientras uno cena, el otro observa, y después cambiáis.</p>
<div class="table-wrap"><table><caption class="eyebrow" style="text-align:left">Ejemplo: grupo de 24 personas</caption><thead><tr><th scope="col">Momento</th><th scope="col">Turno A (12)</th><th scope="col">Turno B (12)</th></tr></thead>
<tbody><tr><th scope="row">Primera parte</th><td>Observación</td><td>Cena</td></tr><tr><th scope="row">Segunda parte</th><td>Cena</td><td>Observación</td></tr></tbody></table></div>
<h2>Qué incluye</h2><ul><li>Cena con productos de la comarca para todo el grupo</li><li>Observación guiada con telescopio por turnos</li><li>Fecha elegida según el calendario lunar</li><li>Cambio de fecha si hay nubes</li></ul></div>
<div><div class="frame">{img('cena', 'Cena al aire libre bajo los árboles con guirnaldas de luces', 600, 750, '(max-width:900px) 100vw, 560px')}</div></div></div></section>
<section class="section bg-cream"><div class="container narrow center"><h2>Pide presupuesto</h2><p class="lead">Cuéntanos cuántos sois y qué fechas os vienen bien. Te contestamos en menos de 24 horas.</p>
<a class="btn btn-dark" href="contacto.html?motivo=grupo">Pedir presupuesto</a></div></section>""",
    crumbs=[("Grupos", "grupos-y-empresas.html")], og_img="grupo", preload=preload_for("grupo"))

# ---------- SOBRE NOSOTROS ----------
pages["sobre-nosotros.html"] = page("sobre-nosotros.html",
    "Sobre nosotros · Estrellas de La Serena",
    "Elena, guía de astronomía, y Miguel, que organiza las cenas con productores de la comarca. Astroturismo honesto en La Serena, Badajoz.",
    banner("guia", "Sobre nosotros", "Elena y Miguel", "Enseñamos el cielo de La Serena con honestidad: solo salimos cuando la noche merece la pena.", [("Sobre nosotros", "sobre-nosotros.html")]) +
    f"""<section class="section"><div class="container split">
<div class="frame">{img('guia', 'Telescopio en un trípode bajo la Vía Láctea', 600, 750, '(max-width:900px) 100vw, 560px')}</div>
<div class="prose"><h2>Por qué La Serena</h2><p>La Serena es una llanura enorme, casi sin árboles y con muy poca luz artificial. El cielo llega hasta el horizonte por todos lados, algo difícil de encontrar en España.</p>
<h2>Cómo trabajamos</h2><ul class="ticks"><li><span><b>Grupos de 15 como máximo.</b> Para que nadie se quede sin mirar.</span></li><li><span><b>Calendario lunar.</b> No vendemos noches de luna llena.</span></li><li><span><b>Honestidad con el tiempo.</b> Si hay nubes, cancelamos y te damos otra fecha o te devolvemos el dinero.</span></li><li><span><b>Producto local.</b> Las cenas son de productores de la comarca.</span></li></ul></div></div></section>{CTA}""",
    crumbs=[("Sobre nosotros", "sobre-nosotros.html")], og_img="guia", preload=preload_for("guia"))

# ---------- RUTAS Y CÓMO LLEGAR ----------
def gmap(q): return "https://www.google.com/maps/dir/?api=1&amp;destination=" + q.replace(" ", "+")
POINTS = [
    ("Castillo de Benquerencia de la Serena", "Observación (de octubre a junio) y ruta nocturna, todo el año",
     "Un castillo del siglo XIII en lo alto de un cerro, junto al pueblo, a unos 670 m de altura. Desde arriba, la llanura de La Serena queda abierta por todos lados.",
     "En coche por la carretera EX-104 desde Castuera. La ruta nocturna sale del pueblo por un sendero fácil hasta el castillo y el mirador de Puerto Ancho.", "Castillo de Benquerencia de la Serena"),
    ("Orilla del embalse de La Serena", "Observación en julio, agosto y septiembre (Perseidas)",
     "El embalse con más superficie de agua de España. En verano observamos en la orilla, sin luces alrededor, y las estrellas se reflejan en el agua.",
     "En coche desde Castuera o Cabeza del Buey. La orilla es grande: el punto exacto, con foto, va en el correo de confirmación.", "Embalse de La Serena"),
    ("Finca de la cena, junto a Castuera", "Observación con cena, todo el año",
     "Una finca de dehesa de un productor de la comarca. Se llega en coche hasta la mesa, así que es el punto más cómodo para personas mayores.",
     "En coche desde Castuera. La dirección exacta va en el correo de confirmación.", "Castuera, Badajoz"),
]
cards = "".join(f'''<article class="card"><div class="card-body"><span class="eyebrow">{i}. {w}</span><h2 style="font-size:30px">{n}</h2><p>{d}</p><p><b>Cómo llegar:</b> {a}</p><div class="card-foot"><a class="link" href="{gmap(q)}" rel="noopener" target="_blank">Abrir ruta en Google Maps</a></div></div></article>''' for i, (n, w, d, a, q) in enumerate(POINTS, 1))
MAP = "https://maps.google.com/maps?q=La%20Serena%2C%20Badajoz&amp;z=10&amp;output=embed"
pages["como-llegar.html"] = page("como-llegar.html",
    "Rutas y puntos de encuentro para ver estrellas en La Serena · Estrellas de La Serena",
    "Tres puntos fijos para ver estrellas en La Serena (Badajoz): el castillo de Benquerencia, el embalse de La Serena en verano y una finca junto a Castuera. Cómo llegar a cada uno.",
    banner("hero", "Rutas y cómo llegar", "Tres puntos fijos, uno por experiencia", "Siempre los mismos, para que nadie se pierda. Solo cambian por temporada, y el tuyo va en el correo de confirmación.", [("Rutas y cómo llegar", "como-llegar.html")]) +
    f"""<section class="section"><div class="container"><div class="cards" style="margin-top:0">{cards}</div></div></section>
<section class="section bg-cream"><div class="container narrow"><h2 class="center">Qué punto toca cada mes</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Experiencia</th><th scope="col">Octubre a junio</th><th scope="col">Julio a septiembre</th></tr></thead>
<tbody><tr><th scope="row">Observación de estrellas</th><td>Castillo de Benquerencia</td><td>Embalse de La Serena</td></tr>
<tr><th scope="row">Ruta nocturna</th><td>Castillo de Benquerencia</td><td>Castillo de Benquerencia</td></tr>
<tr><th scope="row">Observación con cena</th><td>Finca junto a Castuera</td><td>Finca junto a Castuera</td></tr></tbody></table></div>
<p style="margin-top:24px">Llega siempre <b>20 minutos antes de la puesta de sol</b>: hay que aparcar y acostumbrar la vista a la oscuridad. Una noche solo salimos desde un punto, porque Elena guía todas las salidas.</p>
<p><b>Pasaporte de las tres rutas:</b> cada punto tiene su sello. Quien completa los tres se lleva el planisferio de La Serena de regalo.</p></div></section>
<section class="section"><div class="container narrow"><div class="map" data-map="{MAP}"><button class="btn btn-dark" type="button">Ver mapa de la comarca</button></div></div></section>""",
    crumbs=[("Rutas y cómo llegar", "como-llegar.html")], preload=preload_for("hero"))

# ---------- REGALOS ----------
pages["regalos.html"] = page("regalos.html",
    "Regalar una noche de estrellas: tarjeta regalo · Estrellas de La Serena",
    "Regala una noche para ver estrellas en Extremadura con fecha abierta: quien la recibe elige la noche en el calendario lunar. Válida 12 meses. También planisferio y pasaporte de rutas.",
    banner("ruta", "Regalos", "Regala una noche de estrellas", "Con fecha abierta: quien la recibe elige su noche sin luna en el calendario.", [("Regalos", "regalos.html")]) +
    """<section class="section"><div class="container split top">
<div class="prose"><h2>Tarjeta regalo</h2><ul class="ticks"><li><span><b>Fecha abierta.</b> La persona que la recibe elige la noche en el calendario lunar.</span></li><li><span><b>Válida 12 meses.</b> Si esa noche hay nubes, cambia de fecha sin perderla.</span></li><li><span><b>Cualquier experiencia.</b> Observación (35 €), ruta nocturna (25 €) u observación con cena (60 €) por persona.</span></li></ul>
<h2>Para llevarse a casa</h2><p>Se compran en la salida, sin envíos:</p><ul><li><b>Planisferio de La Serena:</b> una rueda para encontrar las constelaciones desde casa, con el horizonte de la llanura.</li><li><b>Pasaporte de las tres rutas:</b> para niños, con un sello en cada punto de encuentro.</li><li><b>Linterna de luz roja:</b> la misma que prestamos en las salidas.</li></ul></div>
<form id="gift-form" class="form" novalidate><h2 style="font-size:30px">Comprar una tarjeta regalo</h2>
<label for="g-exp">Experiencia</label><select id="g-exp"><option value="35">Observación de estrellas · 35 €</option><option value="25">Ruta nocturna · 25 €</option><option value="60">Observación con cena · 60 €</option></select>
<label for="g-ppl">Personas (1–15)</label><input id="g-ppl" type="number" min="1" max="15" value="2" inputmode="numeric">
<label for="g-para">Para quién</label><input id="g-para" autocomplete="off">
<label for="g-name">Tu nombre</label><input id="g-name" autocomplete="name">
<label for="g-mail">Tu correo electrónico</label><input id="g-mail" type="email" autocomplete="email">
<div class="check"><input type="checkbox" id="g-priv"><label for="g-priv" style="all:unset">He leído la <a href="privacidad.html">política de privacidad</a>. Usamos estos datos solo para enviarte la tarjeta.</label></div>
<div class="total"><span>Total</span><b id="g-total">70 €</b></div>
<p class="err" id="g-err" role="alert"></p><button class="btn btn-dark" type="submit">Comprar tarjeta regalo</button></form></div></section>""",
    crumbs=[("Regalos", "regalos.html")], scripts=("main.js", "regalo.js"), og_img="ruta", preload=preload_for("ruta"))

# ---------- FAQ ----------
pages["preguntas-frecuentes.html"] = page("preguntas-frecuentes.html",
    "Preguntas frecuentes sobre la observación de estrellas · Estrellas de La Serena",
    "Qué pasa si está nublado, por qué no salimos en luna llena, si pueden venir niños, si se hace en inglés y cómo llegar. Resolvemos tus dudas.",
    banner("cielo", "Preguntas frecuentes", "Lo que más nos preguntáis", "Ordenadas según los mensajes que más recibimos.", [("Preguntas frecuentes", "preguntas-frecuentes.html")]) +
    f"""<section class="section"><div class="container"><div class="faq" style="margin-top:0">{faq_html(FAQ)}</div>
<p class="center" style="margin-top:40px"><a class="btn btn-dark" href="reservar.html">Elegir mi noche</a></p>
<p class="center" style="margin-top:20px">¿No encuentras tu pregunta? <a href="contacto.html">Escríbenos</a>.</p></div></section>""",
    crumbs=[("Preguntas frecuentes", "preguntas-frecuentes.html")], schema=[faq_schema(FAQ)], preload=preload_for("cielo"))

# ---------- CONTACTO ----------
pages["contacto.html"] = page("contacto.html",
    "Contacto · Estrellas de La Serena",
    "Escríbenos para dudas, grupos o empresas. Te contestamos en menos de 24 horas. Estrellas de La Serena, Benquerencia de la Serena (Badajoz).",
    banner("hero", "Contacto", "Escríbenos", "Para dudas, grupos o empresas. Te contestamos en menos de 24 horas.", [("Contacto", "contacto.html")]) +
    f"""<section class="section"><div class="container split top">
<div class="prose"><h2>Datos de contacto</h2><ul class="ticks"><li><span><b>Correo:</b> <a href="mailto:{EMAIL}">{EMAIL}</a></span></li><li><span><b>Teléfono:</b> <a href="tel:+34600000000">{PHONE}</a></span></li><li><span><b>Zona:</b> Benquerencia de la Serena (Badajoz)</span></li></ul>
<p>¿Quieres reservar directamente? Usa el <a href="reservar.html">calendario de reservas</a>.</p></div>
<form id="contact-form" class="form" novalidate><label for="c-name">Nombre</label><input id="c-name" autocomplete="name">
<label for="c-mail">Correo electrónico</label><input id="c-mail" type="email" autocomplete="email">
<label for="c-topic">Motivo</label><select id="c-topic"><option>Duda sobre una experiencia</option><option>Grupo o empresa</option><option>Otro</option></select>
<label for="c-msg">Mensaje</label><textarea id="c-msg"></textarea>
<div class="check"><input type="checkbox" id="c-priv"><label for="c-priv" style="all:unset">He leído la <a href="privacidad.html">política de privacidad</a>. Usamos estos datos solo para responderte.</label></div>
<p class="err" role="alert"></p><button class="btn btn-dark" type="submit">Enviar mensaje</button></form></div></section>""",
    crumbs=[("Contacto", "contacto.html")], preload=preload_for("hero"))

# ---------- LEGALES ----------
PEND = '<mark class="pend">pendiente</mark>'
def fuentes(items):
    li = "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in items)
    return f'<h2>Normativa y fuentes</h2><ul class="src">{li}</ul>'
L_LSSI = ("Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI), arts. 10 y 22", "https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758")
L_RGPD = ("Reglamento (UE) 2016/679, General de Protección de Datos (RGPD)", "https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32016R0679")
L_LOPD = ("Ley Orgánica 3/2018, de Protección de Datos Personales y garantía de los derechos digitales (LOPDGDD)", "https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673")
L_CONS = ("Real Decreto Legislativo 1/2007, Ley General para la Defensa de los Consumidores y Usuarios (art. 103 l)", "https://www.boe.es/buscar/act.php?id=BOE-A-2007-20555")
L_TUR = ("Junta de Extremadura: declaración responsable de empresa turística alternativa e inscripción en el Registro General de Empresas y Actividades Turísticas", "https://www.juntaex.es/w/3181")
L_HOJ = ("Junta de Extremadura: hojas de reclamaciones para empresas (Decreto 144/2006)", "https://www.juntaex.es/w/1852")
L_ODR = ("Ministerio de Consumo: la plataforma europea de resolución de litigios en línea dejó de funcionar el 20 de julio de 2025", "https://portal-cec.consumo.gob.es/es/comunicacion/noticias/2025/la-plataforma-europea-para-la-resolucion-de-litigios-en-linea-dejara-de")
L_CK = ("AEPD: Guía sobre el uso de las cookies", "https://www.aepd.es/guias/guia-cookies.pdf")
L_CKA = ("AEPD: Guía sobre cookies para medir la audiencia (enero de 2024)", "https://www.aepd.es/guias/guia-cookies-analiticas-externas.pdf")
L_AEPD = ("Agencia Española de Protección de Datos: sede electrónica para reclamar", "https://sedeagpd.gob.es")
L_UNS = ("Licencia de Unsplash", "https://unsplash.com/license")
NOTA = '<p class="note"><b>Caso práctico de clase.</b> Estrellas de La Serena es un negocio ficticio de un ejercicio de 2.º DAM (IES Donoso Cortés). Los textos están redactados como los usaría el negocio real; lo marcado como <mark class="pend">pendiente</mark> son datos que el cliente tendría que darnos y que no inventamos. En esta web no se cobra nada y los formularios no envían datos a ningún servidor.</p>'
LEGAL = {
    "aviso-legal.html": ("Aviso legal", "Datos del titular de Estrellas de La Serena, condiciones de uso de la web, propiedad intelectual y reclamaciones.",
        NOTA + f"""<h2>1. Quiénes somos</h2>
<p>En cumplimiento del artículo 10 de la LSSI, estos son los datos del titular de esta web:</p>
<ul><li><b>Titular:</b> Estrellas de La Serena (Elena y Miguel, nombre completo {PEND})</li><li><b>NIF:</b> {PEND}</li><li><b>Domicilio:</b> Benquerencia de la Serena (Badajoz), dirección completa {PEND}</li><li><b>Correo:</b> <a href="mailto:{EMAIL}">{EMAIL}</a></li><li><b>Teléfono:</b> {PHONE}</li><li><b>Registro turístico:</b> inscrita en el Registro General de Empresas y Actividades Turísticas de Extremadura como empresa turística alternativa, n.º {PEND}</li></ul>
<h2>2. Para qué sirve esta web</h2>
<p>Informar sobre nuestras experiencias de astroturismo en la comarca de La Serena (observación de estrellas, ruta nocturna y observación con cena), consultar el calendario, reservar plaza, comprar tarjetas regalo y contactar con nosotros. Las condiciones de cada reserva están en <a href="condiciones-de-reserva.html">Condiciones de reserva</a>.</p>
<h2>3. Condiciones de uso</h2>
<p>Al navegar por la web aceptas usarla de buena fe: no introducir datos de otras personas sin su permiso, no intentar dañar la web ni acceder a partes no públicas, y no usar sus contenidos con fines comerciales sin pedirnos permiso.</p>
<h2>4. Propiedad intelectual</h2>
<p>Los textos, el logotipo y el diseño de la web son de Estrellas de La Serena. Las fotografías son de Unsplash y se usan según su licencia, que permite el uso gratuito, también comercial. Puedes enlazar cualquier página de la web.</p>
<h2>5. Enlaces a otras webs</h2>
<p>Algunos botones llevan a servicios de otras empresas, como Google Maps para calcular la ruta al punto de encuentro. No controlamos esas webs: al abrirlas se aplican sus propias condiciones y su política de privacidad.</p>
<h2>6. Reclamaciones</h2>
<p>Si algo no ha ido bien, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a> y te contestamos. También tenemos hojas de reclamaciones oficiales de la Junta de Extremadura a tu disposición en cada salida; basta con pedírselas a Elena.</p>
<p>La plataforma europea de resolución de litigios en línea (ODR) dejó de funcionar el 20 de julio de 2025, así que ya no se enlaza desde las webs de las empresas.</p>
<h2>7. Ley aplicable</h2>
<p>Esta web y las reservas se rigen por la ley española. Si eres consumidor, se aplican siempre las normas que te protegen.</p>
<p class="upd">Última actualización: 4 de diciembre de 2026.</p>
""" + fuentes([L_LSSI, L_TUR, L_HOJ, L_ODR, L_UNS])),
    "condiciones-de-reserva.html": ("Condiciones de reserva", "Cómo funcionan las reservas de Estrellas de La Serena: grupos, luna llena, qué pasa si hay nubes, anulaciones y tarjeta regalo.",
        NOTA + f"""<h2>1. Cómo se reserva</h2>
<p>Eliges la experiencia, la noche en el calendario, el número de personas (hasta 15) y el idioma de la salida, español o inglés. Al terminar recibes un <b>código de reserva</b>: guárdalo, sirve para anularla.</p>
<p>Los precios son por persona y se ven antes de reservar: observación de estrellas, 35 €; ruta nocturna, 25 €; observación con cena en el campo, 60 €. Forma y momento del pago: {PEND}.</p>
<h2>2. Grupos</h2>
<p>Nunca hay más de 15 personas observando a la vez. Para grupos de 16 a 30 personas hacemos dos turnos con cena; se piden en <a href="grupos-y-empresas.html">Grupos y empresas</a>, con presupuesto aparte.</p>
<h2>3. Luna llena</h2>
<p>No hay salidas en luna llena: el calendario no deja elegir esas noches.</p>
<h2>4. Si hay nubes</h2>
<p>A las 12:00 del día de la salida Elena revisa la previsión. Si el cielo no merece la pena, anulamos la salida y te avisamos antes de las 14:00. Tú eliges: <b>otra noche sin coste</b> o la <b>devolución del 100 %</b> de lo pagado.</p>
<h2>5. Si quieres anular tú</h2>
<p>Puedes anular desde la página <a href="reservar.html">Reservar</a> con tu código, sin llamar ni escribir. Las plazas quedan libres para otra persona. Plazos y reembolso cuando anula el cliente: {PEND} (lo decidirán Elena y Miguel).</p>
<p>Al ser una actividad de ocio con fecha fijada, la ley no da el derecho a desistir en 14 días que existe en otras compras por internet (artículo 103 l de la Ley General para la Defensa de los Consumidores y Usuarios). Por eso explicamos aquí qué pasa si anulas.</p>
<h2>6. Menores</h2>
<p>Los niños son bienvenidos, siempre acompañados de un adulto que se hace cargo de ellos durante la salida.</p>
<h2>7. El día de la salida</h2>
<p>El punto de encuentro de tu experiencia, con su enlace a Google Maps, va en la confirmación y en <a href="como-llegar.html">Rutas y cómo llegar</a>. Trae ropa de abrigo y calzado cómodo; no uses linternas blancas ni flash, porque deslumbran al grupo.</p>
<h2>8. Tarjeta regalo</h2>
<p>Tiene fecha abierta y es válida durante 12 meses desde la compra. Quien la recibe elige su noche en el calendario.</p>
<h2>9. Reclamaciones</h2>
<p>Escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>. También puedes pedir una hoja de reclamaciones oficial en la salida.</p>
<p class="upd">Última actualización: 4 de diciembre de 2026.</p>
""" + fuentes([L_CONS, L_HOJ])),
    "privacidad.html": ("Política de privacidad", "Qué datos personales pedimos en Estrellas de La Serena, para qué, durante cuánto tiempo y cómo ejercer tus derechos.",
        NOTA + f"""<h2>1. Responsable</h2>
<p>Estrellas de La Serena (Elena y Miguel), NIF {PEND}, Benquerencia de la Serena (Badajoz). Contacto para todo lo relacionado con tus datos: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>2. Qué datos tratamos, para qué y con qué base legal</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Dónde</th><th scope="col">Datos</th><th scope="col">Para qué</th><th scope="col">Base legal (RGPD, art. 6)</th></tr></thead><tbody>
<tr><td>Reserva</td><td>Nombre, correo, noche, experiencia, número de personas e idioma</td><td>Gestionar tu plaza, mandarte la confirmación y avisarte si se anula por nubes</td><td>Ejecutar el contrato que pides (6.1.b)</td></tr>
<tr><td>Tarjeta regalo</td><td>Tu nombre y correo, y el nombre de quien la recibe</td><td>Emitir la tarjeta y enviártela</td><td>Ejecutar el contrato (6.1.b)</td></tr>
<tr><td>Contacto y grupos</td><td>Nombre, correo, motivo y mensaje</td><td>Responderte y preparar presupuestos de grupo</td><td>Medidas que pides antes de contratar (6.1.b)</td></tr>
<tr><td>Facturación</td><td>Los datos de la factura</td><td>Cumplir las obligaciones fiscales</td><td>Obligación legal (6.1.c)</td></tr></tbody></table></div>
<p>Los campos obligatorios son solo los necesarios para cada cosa. No hacemos perfiles ni tomamos decisiones automáticas sobre ti, y no usamos tus datos para publicidad.</p>
<h2>3. Cuánto tiempo los guardamos</h2>
<p>Los de la reserva y la tarjeta regalo, mientras dure la relación y, después, solo el tiempo que exijan las leyes fiscales y para atender posibles reclamaciones. Los mensajes de contacto que no acaben en reserva, hasta que contestemos y cerremos la consulta.</p>
<h2>4. Quién más los ve</h2>
<p>No vendemos ni cedemos tus datos. Solo los tratarían, por cuenta nuestra y con contrato, los proveedores que necesitemos para funcionar (correo, gestoría, cobro): {PEND}. Si alguno estuviera fuera del Espacio Económico Europeo, sería con las garantías del capítulo V del RGPD.</p>
<p>Al visitar la web, tu navegador pide recursos a otros servicios, que reciben tu dirección IP: GitHub Pages (aloja la web), Google Fonts (tipografías) y Unsplash (fotografías). El mapa de Google solo se carga si pulsas «Ver mapa».</p>
<h2>5. Tus derechos</h2>
<p>Puedes pedirnos acceder a tus datos, corregirlos, borrarlos, limitar su uso, oponerte a él o llevártelos (portabilidad), escribiendo a <a href="mailto:{EMAIL}">{EMAIL}</a>. Te contestamos en un mes como máximo. Si crees que no lo hemos hecho bien, puedes reclamar ante la Agencia Española de Protección de Datos.</p>
<h2>6. Menores</h2>
<p>Para reservar o escribirnos hay que tener al menos 14 años, la edad a partir de la cual la ley permite dar el consentimiento propio en España (LOPDGDD, art. 7). Las reservas con niños las hace un adulto.</p>
<h2>7. Lo que guarda esta web en tu navegador</h2>
<p>Está explicado en la <a href="cookies.html">política de cookies</a>. Esta versión de la web es un caso práctico: las reservas solo se guardan en tu navegador, sin nombre ni correo, y los formularios no envían nada.</p>
<p class="upd">Última actualización: 4 de diciembre de 2026.</p>
""" + fuentes([L_RGPD, L_LOPD, L_AEPD])),
    "cookies.html": ("Política de cookies", "Estrellas de La Serena no usa cookies de publicidad ni de seguimiento. Qué guarda la web en tu navegador y por qué.",
        NOTA + f"""<h2>1. Resumen</h2>
<p>Esta web <b>no usa cookies</b>: ni propias ni de terceros, ni de análisis ni de publicidad. Por eso no te mostramos un aviso de cookies al entrar. Sí guarda tres datos en el almacenamiento de tu navegador, que la ley trata igual que a las cookies, y te los explicamos aquí.</p>
<h2>2. Qué se guarda</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Nombre</th><th scope="col">Dónde</th><th scope="col">Para qué</th><th scope="col">Cuánto dura</th></tr></thead><tbody>
<tr><td><code>esl-lang</code></td><td>localStorage</td><td>Recordar el idioma que elegiste en Reservar</td><td>Hasta que lo borres</td></tr>
<tr><td><code>esl-reservas</code></td><td>localStorage</td><td>Guardar las reservas de esta demostración (código, noche, experiencia, personas, idioma), sin nombre ni correo</td><td>Hasta que lo borres</td></tr>
<tr><td><code>esl-campana</code></td><td>sessionStorage</td><td>Saber de qué anuncio vienes (por ejemplo, <code>?utm_campaign=familias</code>) para apuntarlo en la reserva</td><td>Se borra al cerrar la pestaña</td></tr></tbody></table></div>
<h2>3. Por qué no pedimos permiso</h2>
<p>El idioma y las reservas son técnicos: hacen falta para darte lo que pides, y la elección de idioma es un caso que la AEPD cita expresamente como exento. La campaña solo la usamos nosotros para contar qué anuncios traen reservas: no se cruza con otros datos, no se comparte con nadie, no te sigue por otras webs y desaparece al cerrar la pestaña, como pide la AEPD para la medición de audiencia sin consentimiento.</p>
<h2>4. Servicios de terceros</h2>
<p>El mapa de Google en «Rutas y cómo llegar» solo se carga si pulsas «Ver mapa». Al hacerlo, Google puede instalar sus propias cookies según su política.</p>
<h2>5. Cómo borrarlo</h2>
<p>Desde la configuración de tu navegador, en «Privacidad» o «Datos de sitios», puedes borrar los datos de esta web cuando quieras.</p>
<p class="upd">Última actualización: 4 de diciembre de 2026.</p>
""" + fuentes([L_LSSI, L_CK, L_CKA])),
}
for slug, (t, d, body) in LEGAL.items():
    pages[slug] = page(slug, f"{t} · Estrellas de La Serena", d,
        f"""<section class="section"><div class="container narrow prose"><nav aria-label="Ruta de navegación"><ol class="breadcrumb" style="color:var(--mute)"><li><a href="index.html" style="color:var(--ink)">Inicio</a></li><li aria-current="page">{t}</li></ol></nav><h1 style="font-size:clamp(38px,5vw,56px)">{t}</h1>{body}</div></section>""",
        crumbs=[(t, slug)])

# ---------- 404 ----------
pages["404.html"] = page("404.html", "Página no encontrada · Estrellas de La Serena", "La página que buscas no existe.",
    banner("cielo", "Error 404", "Esta estrella no existe", "La página que buscas no está aquí. Vuelve al inicio o mira el calendario.", [("Página no encontrada", "404.html")]) +
    """<section class="section"><div class="container center"><a class="btn btn-dark" href="index.html">Volver al inicio</a> &nbsp; <a class="link" href="reservar.html">Ver calendario</a></div></section>""")
pages["404.html"] = pages["404.html"].replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')

# ---------- ENGLISH ----------
en_body = f"""<section class="hero">{bg('hero', '')}<div class="container"><div class="hero-text">
<span class="eyebrow">Dark-sky nights in La Serena</span><h1>Stargazing in <em>Extremadura</em>, Spain</h1>
<p class="lead">Guided stargazing in small groups, far from city lights, in English or Spanish. We only go out when the sky is worth it.</p>
<div class="actions"><a class="btn" href="reservar.html?lang=en">See available dates</a></div></div></div></section>
<section class="section"><div class="container"><div class="center"><span class="eyebrow">Experiences</span><h2>Three ways to look up</h2></div>
<div class="table-wrap" style="margin-top:40px"><table><thead><tr><th scope="col">Experience</th><th scope="col">Price per person</th><th scope="col">What it is</th></tr></thead><tbody>
<tr><th scope="row">Stargazing</th><td>35 €</td><td>Constellations with the naked eye, planets and clusters through the telescope.</td></tr>
<tr><th scope="row">Night walk</th><td>25 €</td><td>An easy walk across the plain learning to find your way by the stars. Great for families.</td></tr>
<tr><th scope="row">Stargazing with dinner</th><td>60 €</td><td>Dinner with local produce, then the full stargazing session.</td></tr></tbody></table></div></div></section>
<section class="section bg-cream"><div class="container narrow prose"><h2>If it's cloudy, we don't go</h2><p>Elena checks the forecast at 12:00 on the day. If the night is called off, we email you before 14:00 and you choose another date at no cost or a full refund.</p>
<h2>Meeting points</h2><p>Three fixed spots: the castle of Benquerencia de la Serena, the shore of La Serena reservoir (July to September) and the dinner farm near Castuera. Yours comes in your confirmation email, with a Google Maps link. Arrive 20 minutes before sunset. Bring warm clothes and comfortable shoes; we provide the telescope, blankets and a red torch.</p>
<p><a class="btn btn-dark" href="reservar.html?lang=en">Book your night</a></p></div></section>"""
pages["en.html"] = page("en.html", "Stargazing in Spain: Extremadura dark skies · Estrellas de La Serena",
    "Guided stargazing in La Serena, Extremadura (Spain), in English: small groups of up to 15, moon calendar and a free date change if it's cloudy.",
    en_body, over=True, lang="en", alt=True, preload=preload_for("hero"))

# ---------- PANEL DE ELENA (demo) ----------
pages["panel.html"] = page("panel.html", "Panel de reservas · Estrellas de La Serena", "Panel interno de reservas.",
    """<section class="section"><div class="container"><span class="eyebrow">Uso interno · demostración</span><h1 style="font-size:clamp(38px,5vw,56px)">Panel de reservas</h1>
<p class="lead">Lo que ve Elena: reservas por noche, plazas libres y el botón para anular una noche por nubes. En este caso práctico lee las reservas guardadas en este navegador.</p>
<p><button class="btn btn-dark" type="button" id="p-demo">Añadir 3 reservas de prueba</button> <button class="btn btn-outline" type="button" id="p-reset" style="color:var(--ink);border-color:var(--ink)">Borrar todo</button></p>
<div class="table-wrap"><table><caption class="eyebrow" style="text-align:left">Próximas noches</caption><thead><tr><th scope="col">Noche</th><th scope="col">Experiencia</th><th scope="col">Personas</th><th scope="col">Plazas libres</th><th scope="col">Acción</th></tr></thead><tbody id="p-noches"></tbody></table></div>
<div class="table-wrap" style="margin-top:40px"><table><caption class="eyebrow" style="text-align:left">Todas las reservas (sin nombre ni correo)</caption><thead><tr><th scope="col">Código</th><th scope="col">Noche</th><th scope="col">Experiencia</th><th scope="col">Personas</th><th scope="col">Idioma</th><th scope="col">Total</th><th scope="col">Campaña</th><th scope="col">Estado</th></tr></thead><tbody id="p-todas"></tbody></table></div>
<p id="p-msg" role="status"></p></div></section>""", scripts=("main.js", "datos.js", "panel.js"))
pages["panel.html"] = pages["panel.html"].replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, nofollow">')

# ---------- DATOS DEL ASISTENTE (solo las preguntas frecuentes) ----------
KW = {
    "¿Qué pasa si está nublado?": ["nub", "lluvi", "lluev", "llov", "nublad", "tiempo", "cancel", "devol", "cloud", "rain", "weather", "refund"],
    "¿Por qué no hay salidas en luna llena?": ["luna", "moon", "llena"],
    "¿Qué noches son mejores?": ["mejor", "cuando", "cuándo", "noche", "fecha", "best", "when"],
    "¿Hay que pagar por adelantado?": ["pag", "precio", "cuesta", "cuánto", "cuanto", "€", "euro", "price", "pay"],
    "¿Hacéis salidas para grupos y empresas?": ["grupo", "empresa", "group", "company", "30", "20", "25"],
    "¿Pueden venir niños?": ["niñ", "nin", "hij", "famil", "kid", "child"],
    "¿Hacéis salidas para colegios o asociaciones de mayores?": ["coleg", "instituto", "escuel", "alumn", "mayor", "jubil", "pension", "asociaci", "school"],
    "¿Se hace en inglés?": ["ingl", "english", "idioma", "language"],
    "¿Cómo llego al punto de encuentro?": ["llego", "llegar", "dónde", "donde", "punto", "encuentro", "mapa", "coche", "where", "how to get"],
    "¿Siempre es en el mismo sitio?": ["sitio", "lugar", "mismo", "embalse", "castillo", "ruta", "verano"],
    "¿Qué tengo que llevar?": ["llevar", "ropa", "abrigo", "frío", "frio", "material", "telescop", "linterna", "bring", "wear"],
    "¿Puedo hacer fotos?": ["foto", "cámara", "camara", "móvil", "photo"],
}
faq_items = [{"q": q, "a": a, "k": KW.get(q, [])} for _, qs in FAQ for q, a in qs]
faq_items.append({"q": "¿Puedo regalar una noche de estrellas?", "a": "Sí: la tarjeta regalo tiene fecha abierta y vale 12 meses. Quien la recibe elige su noche en el calendario.", "k": ["regal", "tarjeta", "gift", "cumple"]})
faq_items.append({"q": "¿Cómo anulo mi reserva?", "a": "En la página de reservas, con tu código. Si la anulamos nosotros por nubes, eliges otra noche o la devolución del 100 %.", "k": ["anul", "cancelar mi", "cambiar fecha", "código"]})
open(os.path.join(OUT, "assets", "js", "faq-data.js"), "w", encoding="utf-8").write("window.ESL_FAQ=" + json.dumps(faq_items, ensure_ascii=False) + ";\n")

for name, html in pages.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)

# sitemap, robots, manifest, favicon
urls = [n for n in pages if n not in ("404.html", "panel.html")]
prio = {"index.html": "1.0", "reservar.html": "0.9", "experiencias.html": "0.8"}
sm = "".join(f"<url><loc>{BASE}{'' if n == 'index.html' else n}</loc><lastmod>{TODAY}</lastmod><priority>{prio.get(n, '0.6' if 'legal' not in n and n not in LEGAL else '0.2')}</priority></url>" for n in urls)
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(OUT, "site.webmanifest"), "w").write(json.dumps({"name": "Estrellas de La Serena", "short_name": "Estrellas", "start_url": "./", "display": "standalone", "background_color": "#0f1630", "theme_color": "#0f1630", "icons": [{"src": "favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}, ensure_ascii=False, indent=1))
open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0f1630"/><circle cx="20" cy="20" r="15" fill="none" stroke="#fff" stroke-width="1"/><path d="M5 25h30" stroke="#c9a45c" stroke-width="1.2"/><path d="M20 9l1.3 4.7L26 15l-4.7 1.3L20 21l-1.3-4.7L14 15l4.7-1.3z" fill="#c9a45c"/></svg>')
print("páginas:", len(pages))

# ---------- VERSIÓN COMENTADA (defensa/) ----------
import re, shutil
D = os.path.join(OUT, "defensa")
os.makedirs(D, exist_ok=True)
for name, html in pages.items():
    if name in ("404.html", "panel.html"):
        continue
    h = html.replace('href="assets/', 'href="../assets/').replace('src="assets/', 'src="../assets/')
    h = h.replace('href="favicon.svg"', 'href="../favicon.svg"').replace('href="site.webmanifest"', 'href="../site.webmanifest"')
    h = h.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, nofollow">')
    h = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', '', h)
    h = h.replace('<title>', '<title>[Versión comentada] ', 1)
    h = h.replace('</head>', '<link rel="stylesheet" href="../assets/css/porque.css">\n</head>', 1)
    h = h.replace('</body>', '<script src="../assets/js/porque.js" defer></script>\n</body>', 1)
    with open(os.path.join(D, name), "w", encoding="utf-8") as f:
        f.write(h)
print("versión comentada en defensa/")
