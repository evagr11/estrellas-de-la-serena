/* Estrellas de La Serena · capa de datos de las reservas.
   Caso práctico: se guarda en el navegador (localStorage), sin nombre ni correo.
   En un negocio real esto sería una base de datos en un servidor con la misma estructura.

   Reserva = { codigo, experiencia: 'obs'|'ruta'|'cena', noche: 'AAAA-MM-DD', personas: 1..15,
               idioma: 'es'|'en', total: €, campana: 'jovenes'|'familias'|'mayores'|…|'directo', estado: 'confirmada'|'anulada'|'anulada_nubes', creada, anulada? }
   Reglas: una sola salida por noche (Elena guía todas) y 15 plazas por noche. */
window.ESL = (function () {
  var KEY = 'esl-reservas', MAX = 15;
  var NOMBRES = { obs: 'Observación de estrellas', ruta: 'Ruta nocturna', cena: 'Observación con cena' };
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
  function save(db) { try { localStorage.setItem(KEY, JSON.stringify(db)); return true; } catch (e) { return false; } }
  function activas(noche) { return load().filter(function (r) { return r.noche === noche && r.estado === 'confirmada'; }); }
  function info(noche) {
    var a = activas(noche), ocup = a.reduce(function (s, r) { return s + r.personas; }, 0);
    return { experiencia: a.length ? a[0].experiencia : null, ocupadas: ocup, libres: MAX - ocup };
  }
  function puede(noche, exp, personas) {
    var i = info(noche);
    if (i.experiencia && i.experiencia !== exp) return { ok: false, motivo: 'otra', exp: i.experiencia };
    if (personas > i.libres) return { ok: false, motivo: 'llena', libres: i.libres };
    return { ok: true };
  }
  // Campaña de origen: se guarda el utm_campaign del enlace por el que llegó (sin cookies, solo en esta pestaña)
  try { var q = new URLSearchParams(location.search).get('utm_campaign'); if (q) sessionStorage.setItem('esl-campana', q.slice(0, 40)); } catch (e) {}
  function campana() { try { return sessionStorage.getItem('esl-campana') || 'directo'; } catch (e) { return 'directo'; } }
  function crear(r) { var db = load(); r.estado = 'confirmada'; r.campana = campana(); r.creada = new Date().toISOString(); db.push(r); save(db); return r; }
  function anular(codigo, estado) {
    var db = load(), c = String(codigo || '').trim().toUpperCase(), hit = null;
    db.forEach(function (r) { if (r.codigo === c && r.estado === 'confirmada') { r.estado = estado || 'anulada'; r.anulada = new Date().toISOString(); hit = r; } });
    if (hit) save(db); return hit;
  }
  function anularNoche(noche) {
    var db = load(), n = 0;
    db.forEach(function (r) { if (r.noche === noche && r.estado === 'confirmada') { r.estado = 'anulada_nubes'; r.anulada = new Date().toISOString(); n++; } });
    save(db); return n;
  }
  return { campana: campana, MAX: MAX, NOMBRES: NOMBRES, load: load, save: save, info: info, puede: puede, crear: crear, anular: anular, anularNoche: anularNoche };
})();
