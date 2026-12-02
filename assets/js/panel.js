/* Panel de Elena (demo): reservas por noche, plazas libres y anulación de una noche por nubes. */
(function () {
  if (!window.ESL) return;
  var $ = function (id) { return document.getElementById(id); };
  var EST = { confirmada: 'Confirmada', anulada: 'Anulada por el cliente', anulada_nubes: 'Anulada por nubes' };
  function fecha(iso) { var p = iso.split('-'); return new Date(+p[0], +p[1] - 1, +p[2]).toLocaleDateString('es-ES', { weekday: 'short', day: 'numeric', month: 'short' }); }
  function td(tr, txt) { var c = document.createElement('td'); c.textContent = txt; tr.appendChild(c); return c; }
  function draw() {
    var db = ESL.load(), noches = {};
    db.forEach(function (r) { if (r.estado === 'confirmada') { noches[r.noche] = noches[r.noche] || { exp: r.experiencia, n: 0 }; noches[r.noche].n += r.personas; } });
    var tb = $('p-noches'); tb.textContent = '';
    var keys = Object.keys(noches).sort();
    if (!keys.length) { var tr0 = document.createElement('tr'); var c0 = td(tr0, 'No hay reservas activas. Reserva en el calendario o añade reservas de prueba.'); c0.colSpan = 5; tb.appendChild(tr0); }
    keys.forEach(function (k) {
      var tr = document.createElement('tr'); td(tr, fecha(k)); td(tr, ESL.NOMBRES[noches[k].exp]); td(tr, noches[k].n); td(tr, ESL.MAX - noches[k].n);
      var c = td(tr, ''); var b = document.createElement('button'); b.type = 'button'; b.className = 'btn btn-dark'; b.style.padding = '8px 14px'; b.textContent = 'Anular por nubes';
      b.addEventListener('click', function () { var n = ESL.anularNoche(k); $('p-msg').textContent = n + ' reserva(s) del ' + fecha(k) + ' anuladas por nubes. Cada cliente recibiría el aviso antes de las 14:00 con el enlace para elegir otra noche o pedir la devolución.'; draw(); });
      c.appendChild(b); tb.appendChild(tr);
    });
    var tb2 = $('p-todas'); tb2.textContent = '';
    db.slice().reverse().forEach(function (r) { var tr = document.createElement('tr'); td(tr, r.codigo); td(tr, fecha(r.noche)); td(tr, ESL.NOMBRES[r.experiencia]); td(tr, r.personas); td(tr, r.idioma.toUpperCase()); td(tr, r.total + ' €'); td(tr, r.campana || 'directo'); td(tr, EST[r.estado] || r.estado); tb2.appendChild(tr); });
  }
  $('p-demo').addEventListener('click', function () {
    var d = new Date(); d.setDate(d.getDate() + 3);
    var iso = function (x) { return x.getFullYear() + '-' + String(x.getMonth() + 1).padStart(2, '0') + '-' + String(x.getDate()).padStart(2, '0'); };
    var n1 = iso(d); d.setDate(d.getDate() + 2); var n2 = iso(d);
    [['obs', n1, 4, 'es', 35, 'familias'], ['obs', n1, 2, 'en', 35, 'extranjeros'], ['cena', n2, 6, 'es', 60, 'jovenes']].forEach(function (x) { var c = ESL.crear({ codigo: 'DEMO-' + Math.random().toString(36).slice(2, 6).toUpperCase(), experiencia: x[0], noche: x[1], personas: x[2], idioma: x[3], total: x[2] * x[4] }); c.campana = x[5]; var db = ESL.load(); db[db.length - 1].campana = x[5]; ESL.save(db); });
    $('p-msg').textContent = 'Añadidas 3 reservas de prueba (datos de demostración, no reales).'; draw();
  });
  $('p-reset').addEventListener('click', function () { ESL.save([]); $('p-msg').textContent = 'Reservas borradas de este navegador.'; draw(); });
  draw();
})();
