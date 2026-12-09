// Estrellas de La Serena · calendario lunar y reserva (pago simulado)
(() => {
  const $ = (id) => document.getElementById(id);
  const EXP = {
    obs: { es: 'Observación de estrellas', en: 'Stargazing', p: 35 },
    ruta: { es: 'Ruta nocturna', en: 'Night walk', p: 25 },
    cena: { es: 'Observación con cena', en: 'Stargazing with dinner', p: 60 }
  };
  const T = {
    es: { m: ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'], d: ['L','M','X','J','V','S','D'], pick: 'Elige un día en el calendario', full: 'luna llena, sin salida', best: 'cielo más oscuro', e1: 'Elige una noche en el calendario.', e2: 'Máximo 15 personas por salida. Para más, consulta Grupos y empresas.', e3: 'Escribe tu nombre.', e4: 'Revisa el correo electrónico.', e5: 'Marca que has leído la política de privacidad y las condiciones de reserva.', e6: 'Esa noche ya hay salida de «{x}» y solo hay una salida por noche. Elige esa experiencia u otra noche.', e7: 'Esa noche solo quedan {n} plazas libres.', e7s: 'Esa noche solo queda 1 plaza libre.', fullN: 'completa', done: 'Reserva confirmada', code: 'Código', exp: 'Experiencia', night: 'Noche', ppl: 'Personas', tot: 'Total', meet: 'Punto de encuentro', meetv: 'Castillo de Benquerencia de la Serena', meetE: 'Orilla del embalse de La Serena (punto exacto con foto en el correo)', meetF: 'Finca de la cena, junto a Castuera (dirección exacta en el correo)', when: '20 minutos antes de la puesta de sol', bring: 'Qué traer', bringv: 'Ropa de abrigo, calzado cómodo y agua. Nada de linternas blancas: te prestamos una roja.', cloud: 'Si hay nubes te escribimos ese día antes de las 14:00 para cambiar de fecha o devolverte el dinero.', again: 'Hacer otra reserva' },
    en: { m: ['January','February','March','April','May','June','July','August','September','October','November','December'], d: ['M','T','W','T','F','S','S'], pick: 'Pick a day on the calendar', full: 'full moon, no trip', best: 'darkest sky', e1: 'Pick a night on the calendar.', e2: '15 people max per session. For more, see Groups.', e3: 'Please write your name.', e4: 'Please check your email.', e5: 'Please confirm the privacy policy and the booking conditions.', e6: 'That night already has a «{x}» session and there is only one session per night. Choose that experience or another night.', e7: 'Only {n} places left that night.', e7s: 'Only 1 place left that night.', fullN: 'fully booked', done: 'Booking confirmed', code: 'Code', exp: 'Experience', night: 'Night', ppl: 'People', tot: 'Total', meet: 'Meeting point', meetv: 'Castle of Benquerencia de la Serena', meetE: 'Shore of La Serena reservoir (exact spot with a photo in your email)', meetF: 'The dinner farm near Castuera (exact address in your email)', when: '20 minutes before sunset', bring: 'What to bring', bringv: 'Warm clothes, comfortable shoes and water. No white torches: we lend you a red one.', cloud: 'If it is cloudy we email you that day before 14:00 to change the date or refund you.', again: 'Make another booking' }
  };
  const store = { get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  const params = new URLSearchParams(location.search);
  let lang = params.get('lang') === 'en' ? 'en' : (store.get('esl-lang') || 'es');
  const today = new Date(); today.setHours(0, 0, 0, 0);
  let view = new Date(today.getFullYear(), today.getMonth(), 1);
  const maxView = new Date(today.getFullYear(), today.getMonth() + 6, 1);
  let sel = null;
  // Edad de la luna (luna nueva de referencia: 6 ene 2000 18:14 UTC; mes sinódico 29,530588853 días)
  const SYN = 29.530588853, REF = Date.UTC(2000, 0, 6, 18, 14);
  const age = (d) => { let a = ((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate(), 22) - REF) / 864e5) % SYN; return a < 0 ? a + SYN : a; };
  const isFull = (d) => Math.abs(age(d) - 14.77) <= 2.2;
  const isBest = (d) => { const a = age(d); return a <= 4 || a >= SYN - 4; };
  const moon = (a) => { const f = a / SYN, lit = Math.cos(2 * Math.PI * f), rx = Math.abs(lit) * 7, wax = f < 0.5, sw = lit > 0 ? (wax ? 0 : 1) : (wax ? 1 : 0); return `<svg viewBox="-8 -8 16 16" aria-hidden="true"><circle r="7" fill="#2b3566"/><path d="M0 -7 A7 7 0 0 ${wax ? 1 : 0} 0 7 A${rx.toFixed(2)} 7 0 0 ${sw} 0 -7Z" fill="#f4eedc"/></svg>`; };
  const iso = (d) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const fmt = (d) => d.toLocaleDateString(lang === 'es' ? 'es-ES' : 'en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
  function drawCal() {
    const t = T[lang];
    $('month').textContent = t.m[view.getMonth()] + ' ' + view.getFullYear();
    $('prev').disabled = view <= new Date(today.getFullYear(), today.getMonth(), 1);
    $('next').disabled = view >= maxView;
    const first = (new Date(view.getFullYear(), view.getMonth(), 1).getDay() + 6) % 7;
    const n = new Date(view.getFullYear(), view.getMonth() + 1, 0).getDate();
    let h = t.d.map((x) => `<div class="dow" aria-hidden="true">${x}</div>`).join('');
    for (let i = 0; i < first; i++) h += '<div class="day blank" aria-hidden="true"></div>';
    for (let i = 1; i <= n; i++) {
      const d = new Date(view.getFullYear(), view.getMonth(), i), past = d < today, full = isFull(d), best = !past && !full && isBest(d);
      const booked = window.ESL && !past && !full && ESL.info(iso(d)).libres <= 0;
      const lab = fmt(d) + (full ? ' · ' + t.full : booked ? ' · ' + t.fullN : best ? ' · ' + t.best : '');
      h += `<button type="button" class="day${past ? ' past' : ''}${full ? ' full' : ''}${best ? ' best' : ''}${sel && +sel === +d ? ' sel' : ''}" data-d="${+d}" aria-label="${lab}" ${past || full || booked ? 'disabled' : ''}>${i}${moon(age(d))}</button>`;
    }
    $('cal').innerHTML = h;
  }
  function fillExp() { const v = $('exp').value || params.get('exp') || 'obs'; $('exp').innerHTML = Object.entries(EXP).map(([k, e]) => `<option value="${k}">${e[lang]} · ${e.p} €</option>`).join(''); $('exp').value = EXP[v] ? v : 'obs'; }
  function total() { const n = Math.max(0, Math.min(15, parseInt($('ppl').value, 10) || 0)); $('total').textContent = n * EXP[$('exp').value].p + ' €'; }
  function setLang(l) {
    lang = l; store.set('esl-lang', l);
    document.documentElement.dataset.lang = l;
    document.querySelectorAll('.lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.set === l)));
    $('date').placeholder = T[l].pick; if (sel) $('date').value = fmt(sel);
    $('lng').value = l; fillExp(); drawCal(); total();
  }
  document.querySelectorAll('.lang button').forEach((b) => b.addEventListener('click', () => setLang(b.dataset.set)));
  $('prev').addEventListener('click', () => { view = new Date(view.getFullYear(), view.getMonth() - 1, 1); drawCal(); });
  $('next').addEventListener('click', () => { view = new Date(view.getFullYear(), view.getMonth() + 1, 1); drawCal(); });
  $('cal').addEventListener('click', (e) => { const b = e.target.closest('button.day'); if (!b || b.disabled) return; sel = new Date(+b.dataset.d); $('date').value = fmt(sel); $('err').textContent = ''; drawCal(); if (matchMedia('(max-width:900px)').matches) { $('bookpanel').scrollIntoView({ behavior: 'smooth', block: 'start' }); const x = $('exp'); x.classList.remove('pulse'); void x.offsetWidth; x.classList.add('pulse'); } });
  $('exp').addEventListener('change', total); $('ppl').addEventListener('input', total);
  $('form').addEventListener('submit', (e) => {
    e.preventDefault();
    const t = T[lang], n = parseInt($('ppl').value, 10) || 0;
    const err = !sel ? t.e1 : (n < 1 || n > 15) ? t.e2 : !$('nom').value.trim() ? t.e3 : !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test($('mail').value) ? t.e4 : !$('priv').checked ? t.e5 : '';
    let err2 = '';
    if (!err && window.ESL) { const c = ESL.puede(iso(sel), $('exp').value, n); if (!c.ok) err2 = c.motivo === 'otra' ? t.e6.replace('{x}', EXP[c.exp][lang]) : (c.libres === 1 ? t.e7s : t.e7.replace('{n}', c.libres)); }
    $('err').textContent = err || err2; if (err || err2) return;
    const code = 'ESL-' + Math.random().toString(36).slice(2, 7).toUpperCase(), ex = EXP[$('exp').value];
    const k = $('exp').value, mo = sel.getMonth();
    const place = k === 'cena' ? t.meetF : (k === 'obs' && mo >= 6 && mo <= 8) ? t.meetE : t.meetv;
    const rows = [[t.code, code], [t.exp, ex[lang]], [t.night, fmt(sel)], [t.ppl, n], [t.tot, n * ex.p + ' €'], [t.meet, place + ' · ' + t.when], [t.bring, t.bringv]];
    if (window.ESL) ESL.crear({ codigo: code, experiencia: k, noche: iso(sel), personas: n, idioma: $('lng').value, total: n * ex.p });
    const box = document.createElement('div'); box.className = 'ok'; box.setAttribute('role', 'status');
    const h = document.createElement('h3'); h.textContent = t.done;
    const dl = document.createElement('dl');
    rows.forEach(([a, b]) => { const dt = document.createElement('dt'); dt.textContent = a; const dd = document.createElement('dd'); dd.textContent = b; dl.append(dt, dd); });
    const p = document.createElement('p'); p.textContent = t.cloud;
    const again = document.createElement('button'); again.type = 'button'; again.className = 'btn btn-outline'; again.textContent = t.again;
    box.append(h, dl, p, again);
    $('form').hidden = true; $('bookpanel').appendChild(box); box.scrollIntoView({ behavior: 'smooth', block: 'start' });
    again.addEventListener('click', () => { box.remove(); $('form').reset(); $('form').hidden = false; sel = null; $('date').value = ''; drawCal(); total(); });
  });
  setLang(lang);
  // Anular una reserva con su código
  const cf = document.getElementById('cancel-form');
  if (cf) cf.addEventListener('submit', (e) => {
    e.preventDefault();
    const r = window.ESL && ESL.anular($('cancel-code').value);
    $('cancel-msg').textContent = r ? (lang === 'es' ? 'Reserva ' + r.codigo + ' anulada. Las ' + r.personas + ' plazas de esa noche vuelven a estar libres. Lo que se devuelve está en las condiciones de reserva.' : 'Booking ' + r.codigo + ' cancelled. Its ' + r.personas + ' places are free again. Refunds are explained in the booking conditions.') : (lang === 'es' ? 'No encontramos una reserva activa con ese código en este navegador.' : 'No active booking with that code in this browser.');
    drawCal();
  });
})();
