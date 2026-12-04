/* Versión comentada: botones flotantes «¿Por qué?» con la justificación de cada decisión.
   Cada nota: selector del componente, decisión, por qué y prueba (de la ficha 4 o de la tabla de competencia). */
(function () {
  var page = (location.pathname.split('/').pop() || 'index.html');
  var C = {
    lema: ['El titular es «Ver estrellas en La Serena, Extremadura»', 'Copia cómo busca la gente: «ver estrellas en» + un lugar, y «astroturismo extremadura» es la primera sugerencia de Google para «astroturismo». Nuestra diferencia (solo salimos si el cielo merece la pena) va justo debajo', 'Autocompletado de Google (30 nov. 2026) · 55 % de los clientes vienen de fuera de Extremadura (ficha)'],
    seoExp: ['Cada experiencia tiene su página con un título que responde a una búsqueda concreta', 'La gente no busca el nombre del negocio, busca el plan: «observación de estrellas», «cena bajo las estrellas», «qué hacer en Extremadura con niños»', 'Autocompletado de Google (30 nov. 2026) · 18 % pregunta si pueden ir niños (ficha)'],
    reservar: ['El botón principal es «Ver fechas disponibles» y se reserva sin registrarse', 'Hoy se pierde gente mientras espera respuesta por correo o teléfono. Reservar tiene que ser inmediato y a cualquier hora', 'El 30 % de quienes escriben no reserva porque tardan en contestar (ficha)'],
    cabecera: ['El botón «Reservar» se queda fijo en la cabecera al bajar', 'Se puede reservar desde cualquier punto de cualquier página, sin volver arriba', 'Recorrido de 4 clics desde la portada (cuaderno, apartado 5)'],
    idioma: ['Selector ES · EN siempre visible arriba', 'Uno de cada cinco clientes es extranjero, y el cliente pidió reservar en español e inglés', '20 % del extranjero (Portugal y Reino Unido) y 16 % de los mensajes preguntan por el inglés (ficha)'],
    stats: ['Tres datos bajo el titular: 15 personas, guía bilingüe y 4,9', 'Resumen en un vistazo de lo que nos diferencia. Solo usamos cifras que están en la ficha', 'Máximo de 15 y 4,9 de la cena (ficha); el encargo prohíbe inventar cifras'],
    features: ['Cuatro promesas: grupos pequeños, calendario lunar, nubes y dos idiomas', 'Son las cuatro dudas que más frenan una reserva, contestadas antes de que nadie pregunte', 'Mensajes: nubes 26 %, inglés 16 % (ficha); «lo que no quiere»: luna llena y más de 15 (ficha)'],
    cards: ['Tres experiencias con precio por persona a la vista', 'Precios claros desde el principio: nadie tiene que escribir para saber cuánto cuesta', 'Precios de la ficha: 35 €, 25 € y 60 €'],
    cena: ['La cena lleva la etiqueta «4,9 de 5»', 'Es la experiencia mejor valorada y la de más ingreso por persona', '4,9 con cena frente a 4,6 solo observación (ficha)'],
    nubes: ['Política de nubes en tres pasos: 12:00, aviso antes de las 14:00 y tú eliges', 'Es la duda número uno y el miedo de Elena: una noche nublada es un cliente que no vuelve. Contada así, deja de ser un riesgo para quien reserva', '26 % de los mensajes; 1 de cada 6 noches se cancela por nubes (ficha). Ningún competidor la explica (tabla)'],
    grupos: ['Bloque de grupos en dos turnos en la portada', 'Los grupos son lo que más dinero deja, pero sin pasar de 15 personas observando', '«Un grupo de 25 es lo que tres meses de parejas» (Miguel, ficha) · 20 % de los mensajes'],
    faq: ['Preguntas frecuentes ordenadas por lo que más se pregunta', 'Responden solas lo que hoy contesta Elena a mano, y ella solo tiene 3 horas a la semana', 'De 150 mensajes: nubes 26 %, grupos 20 %, cómo llegar 20 %, niños 18 %, inglés 16 % (ficha)'],
    renunciaOpiniones: ['Renuncia: no hay sección de opiniones ni testimonios', 'Las reseñas solo las pueden dar los clientes. Inventarlas es línea roja del encargo y práctica desleal en España desde 2022', 'Normas del encargo de la fase 1'],
    calendario: ['Calendario lunar: la luna llena no se puede elegir y las noches más oscuras salen en dorado', 'La norma del cliente queda en la propia web y no depende de que alguien se acuerde. El dorado es el mismo color de la marca: el color también informa', '«No quiere vender en las noches de luna llena» (ficha) · línea roja del encargo'],
    personas: ['El campo de personas no deja pasar de 15', 'Respeta el máximo del cliente. Para más, se deriva a Grupos y empresas', '«Ni grupos de más de 15 personas en la observación» (ficha)'],
    idiomaReserva: ['Se elige el idioma de la web y el de la salida', 'Un visitante extranjero tiene que poder reservar entero en inglés', '20 % del extranjero y 16 % de los mensajes por el inglés (ficha)'],
    privacidad: ['Casilla de privacidad obligatoria antes de enviar', 'Pedimos nombre y correo, así que hace falta un aviso de privacidad', 'Línea roja del encargo: pedir datos personales sin aviso de privacidad'],
    sinRegistro: ['«Reservar sin registrarme»', 'Crear una cuenta es un paso más donde se pierde gente; solo pedimos lo justo para la reserva', 'El 30 % se pierde por la espera (ficha); se comprobará en la prueba con un usuario del viernes 4'],
    asideExp: ['Caja fija con precio, duración, grupo, idioma y punto de encuentro', 'Lo que hace falta para decidir está siempre a la vista al bajar, con el botón «Elegir fecha», que lleva al calendario con la experiencia ya elegida', 'Recorrido de 4 clics (cuaderno, apartado 5)'],
    puntoEncuentro: ['Punto de encuentro fijo y explicado', 'Con la plataforma la gente llegaba sin saber adónde ir', '«Los clientes llegaban sin saber dónde era el punto de encuentro» (ficha) · 20 % de los mensajes'],
    mapa: ['El mapa de Google solo se carga al pulsar «Ver mapa»', 'Así la página carga más rápido y no hay cookies de Google sin permiso, ni hace falta un banner de cookies', 'Rendimiento y buenas prácticas en Lighthouse'],
    turnos: ['Tabla de dos turnos: mientras unos cenan, otros observan', 'Permite grupos de hasta 30 sin romper el máximo de 15 observando', 'Frase de Miguel y «lo que no quiere» (ficha)'],
    entreSemana: ['Idea propia: noches de empresa entre semana', 'Lleva los grupos a los días que hoy están vacíos, sin quitar plazas del fin de semana a parejas y familias', 'Entre semana las salidas van al 30 % (ficha). Medida: ocupación entre semana y presupuestos de grupo por trimestre'],
    renunciaDescuento: ['Renuncia: no hay descuento para residentes', 'Ya se probó y no funcionó', '«Un descuento para residentes: casi nadie lo usó» (ficha)'],
    pie: ['Aviso en el pie: caso práctico con datos ficticios', 'Honestidad: el negocio es de una ficha de clase y no hay que hacer pasar nada por real', 'Normas del encargo sobre datos de la ficha'],
    contacto: ['Formulario con motivo «Grupo o empresa» y casilla de privacidad', 'Los grupos piden presupuesto en un paso; y como pedimos datos, hay aviso de privacidad', '20 % de los mensajes son de grupos (ficha) · línea roja del encargo'],
    rutas: ['Tres puntos fijos, uno por experiencia, que solo cambian por temporada', 'Fijos para que nadie se pierda, como pasaba con la plataforma; con rotación para que quien repite vea otro paisaje. Una sola salida por noche porque Elena guía todas', '«Llegaban sin saber dónde era el punto de encuentro» (ficha) · 6,48/7 en «repetiría» (Solano-Sánchez et al., 2024)'],
    mapsLink: ['Cada punto con su botón «Abrir ruta en Google Maps» y sin tiempos de viaje inventados', 'El móvil calcula la ruta desde donde esté cada uno; nosotros no damos minutos que no podemos comprobar', '20 % de los mensajes preguntan cómo llegar (ficha) · 9 de cada 10 turistas contratan actividades desde el móvil (Exceltur)'],
    temporada: ['En verano la observación pasa al embalse de La Serena', 'Agosto y las Perseidas son el pico: el embalse da más sitio y un paisaje distinto para repetir', 'Picos en agosto y con las Perseidas (ficha)'],
    pasaporte: ['Idea propia: pasaporte de las tres rutas, con un sello por punto', 'Convierte las tres rutas en un motivo para volver, sin bajar precios: el premio es un planisferio, no un descuento', 'El descuento a residentes no funcionó (ficha) · los astroturistas quieren repetir (6,48/7)'],
    material: ['Bloque «Lo ponemos nosotros / Lo traes tú»', 'Quita dudas antes de reservar y evita que alguien llegue sin abrigo o con una linterna blanca que deslumbra a todos', 'Preguntas de los clientes y FAQ (ficha); el material es lo que pide la observación'],
    colegios: ['Línea nueva: colegios e institutos, entre semana y en invierno', 'Llena los días vacíos con grupos que ya existen y en la época en que anochece pronto. Dos turnos para no pasar de 15 observando', 'Entre semana al 30 % (ficha) · el 8,3 % de las actividades de El Anillo fueron escolares (Junta de Extremadura)'],
    mayores: ['Línea nueva: asociaciones de mayores, en la finca y por teléfono', 'Se llega en coche hasta el sitio y se organiza con la asociación por teléfono, porque este público reserva menos por internet', 'Solo el 40 % de los mayores de 55 ha reservado actividades online (YouGov, 2026) · entre semana al 30 % (ficha)'],
    regalo: ['Tarjeta regalo con fecha abierta, válida 12 meses', 'Encaja con la política de nubes: no hay fecha que perder. Y se vende en cualquier época, también en invierno', 'Picos en agosto (ficha): la tarjeta reparte las ventas en el año · el pago es simulado'],
    tienda: ['Renuncia: no hay tienda online con envíos', 'Los productos se compran en la salida: enviar paquetes es trabajo que el cliente no puede asumir', '3 horas a la semana y ninguna en verano (ficha)'],
    anular: ['Anular la reserva con el código, sin llamar ni escribir', 'Libera las plazas al momento para otra persona. La reserva no se borra: cambia de estado a «anulada», así Elena sabe qué pasó', 'Estructura de datos de la reserva (cuaderno) · Elena solo tiene 3 h a la semana (ficha)'],
    unaSalida: ['Una sola salida por noche y 15 plazas: si la noche ya tiene otra experiencia, no deja mezclarlas', 'Elena guía todas las salidas, así que el sistema no puede vender dos a la vez', '«Ni grupos de más de 15 personas en la observación» (ficha)'],
    ingles: ['Página en inglés con hreflang y titular «Stargazing in Extremadura, Spain»', 'Quien busca desde Reino Unido escribe «stargazing spain» o «best stargazing spain»; Google le enseña esta página y no tiene que traducir nada', '20 % del extranjero y 16 % de los mensajes por el inglés (ficha)']
  };
  var MAP = {
    'index.html': [['.hero h1', 'lema'], ['.hero .actions .btn', 'reservar'], ['.langs', 'idioma'], ['.stats', 'stats'], ['.features', 'features'], ['.story-steps', 'cards'], ['.story-step:last-child .tag', 'cena'], ['.photo-band .steps', 'nubes'], ['.bg-cream .split .btn-dark', 'grupos'], ['.hang', 'colegios'], ['.faq', 'faq'], ['.cta h2', 'renunciaOpiniones'], ['.footer .bottom span', 'pie']],
    'experiencias.html': [['.cards', 'cards'], ['.table-wrap', 'cards'], ['.photo-band .steps', 'nubes']],
    'observacion-de-estrellas.html': [['.banner h1', 'seoExp'], ['.aside-box', 'asideExp'], ['.twocol', 'material'], ['.timeline', 'puntoEncuentro']],
    'ruta-nocturna.html': [['.banner h1', 'seoExp'], ['.aside-box', 'asideExp'], ['.twocol', 'material'], ['.timeline', 'puntoEncuentro']],
    'cena-bajo-las-estrellas.html': [['.banner h1', 'seoExp'], ['.aside-box', 'asideExp'], ['.twocol', 'material'], ['.banner p', 'cena']],
    'reservar.html': [['#cal', 'calendario'], ['#exp', 'unaSalida'], ['#cancel-form', 'anular'], ['.lang', 'idiomaReserva'], ['#ppl', 'personas'], ['#priv', 'privacidad'], ['#form button[type=submit]', 'sinRegistro'], ['.photo-band .steps', 'nubes'], ['.total', 'renunciaDescuento']],
    'grupos-y-empresas.html': [['#colegios', 'colegios'], ['#mayores', 'mayores'], ['.prose h2', 'entreSemana'], ['.table-wrap', 'turnos']],
    'como-llegar.html': [['.cards', 'rutas'], ['.cards .card:first-child .link', 'mapsLink'], ['.table-wrap', 'temporada'], ['.bg-cream .narrow p:last-of-type', 'pasaporte'], ['.map', 'mapa']],
    'regalos.html': [['#gift-form', 'regalo'], ['.prose ul:last-of-type', 'tienda']],
    'preguntas-frecuentes.html': [['.faq', 'faq']],
    'contacto.html': [['#contact-form', 'contacto']],
    'en.html': [['.hero h1', 'ingles']]
  };
  var items = MAP[page] || [];
  var layer = document.createElement('div'); layer.className = 'why-layer'; layer.setAttribute('aria-label', 'Justificaciones de diseño');
  document.body.appendChild(layer);
  var pop = document.createElement('div'); pop.className = 'why-pop'; pop.setAttribute('role', 'dialog'); pop.hidden = true;
  document.body.appendChild(pop);
  var pins = [];
  items.forEach(function (it, i) {
    var el = document.querySelector(it[0]); var n = C[it[1]]; if (!el || !n) return;
    var b = document.createElement('button'); b.type = 'button'; b.className = 'why-btn';
    b.innerHTML = '<span aria-hidden="true">?</span>'; b.setAttribute('aria-label', '¿Por qué? ' + n[0]); b.setAttribute('aria-expanded', 'false');
    b.addEventListener('click', function (e) { e.stopPropagation(); open(b, n); });
    layer.appendChild(b); pins.push([el, b]);
    el.classList.add('why-target');
  });
  function place() {
    pins.forEach(function (p) {
      var r = p[0].getBoundingClientRect();
      p[1].style.top = Math.max(4, r.top + scrollY - 14) + 'px';
      p[1].style.left = Math.min(document.documentElement.clientWidth - 40, Math.max(4, r.right + scrollX - 20)) + 'px';
    });
  }
  function open(b, n) {
    var was = b.getAttribute('aria-expanded') === 'true';
    close(); if (was) return;
    pop.innerHTML = '';
    var h = document.createElement('p'); h.className = 'why-k'; h.textContent = 'Decisión'; pop.appendChild(h);
    var d = document.createElement('p'); d.className = 'why-d'; d.textContent = n[0]; pop.appendChild(d);
    [['Por qué', n[1]], ['Prueba', n[2]]].forEach(function (x) {
      var k = document.createElement('p'); k.className = 'why-k'; k.textContent = x[0]; pop.appendChild(k);
      var t = document.createElement('p'); t.textContent = x[1]; pop.appendChild(t);
    });
    var c = document.createElement('button'); c.type = 'button'; c.className = 'why-close'; c.textContent = 'Cerrar'; c.addEventListener('click', close); pop.appendChild(c);
    pop.hidden = false; b.setAttribute('aria-expanded', 'true');
    var r = b.getBoundingClientRect(); var w = Math.min(360, document.documentElement.clientWidth - 24);
    pop.style.width = w + 'px';
    pop.style.left = Math.max(12, Math.min(r.left + scrollX - w + 36, document.documentElement.clientWidth - w - 12)) + 'px';
    pop.style.top = (r.bottom + scrollY + 8) + 'px';
    c.focus();
  }
  function close() { pop.hidden = true; layer.querySelectorAll('.why-btn').forEach(function (x) { x.setAttribute('aria-expanded', 'false'); }); }
  document.addEventListener('click', function (e) { if (!pop.contains(e.target)) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  addEventListener('resize', place); addEventListener('load', place);
  if (window.ResizeObserver) new ResizeObserver(place).observe(document.body);
  place();
  // barra fija: modo defensa
  var bar = document.createElement('div'); bar.className = 'why-bar';
  bar.innerHTML = '<span><b>Versión comentada</b> · pulsa los <i aria-hidden="true">?</i> dorados para ver por qué cada cosa está así</span>';
  var t = document.createElement('button'); t.type = 'button'; t.textContent = 'Ocultar notas';
  t.addEventListener('click', function () { var off = document.body.classList.toggle('why-off'); t.textContent = off ? 'Mostrar notas' : 'Ocultar notas'; close(); });
  var a = document.createElement('a'); a.href = '../' + (page === 'index.html' ? '' : page); a.textContent = 'Ver la web sin notas';
  bar.appendChild(t); bar.appendChild(a); document.body.appendChild(bar);
})();
