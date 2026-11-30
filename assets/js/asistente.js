/* Asistente de dudas: responde SOLO con las preguntas frecuentes del negocio. Si no encuentra la respuesta, no se la inventa: manda al formulario de contacto. */
(function () {
  var F = window.ESL_FAQ || []; if (!F.length) return;
  var norm = function (t) { return t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
  var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'asis-btn'; btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-controls', 'asis'); btn.textContent = '¿Dudas?';
  var box = document.createElement('div'); box.className = 'asis'; box.id = 'asis'; box.hidden = true; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Asistente de dudas');
  box.innerHTML = '<div class="asis-head"><b>Dudas frecuentes</b><button type="button" class="asis-x" aria-label="Cerrar">×</button></div><div class="asis-log" aria-live="polite"></div><div class="asis-chips"></div><form class="asis-form"><label for="asis-q" class="skip">Tu pregunta</label><input id="asis-q" placeholder="Escribe tu pregunta…" autocomplete="off"><button type="submit">Enviar</button></form><p class="asis-note">Responde con la información de la web. Si no lo sabe, te lo dice.</p>';
  document.body.appendChild(btn); document.body.appendChild(box);
  var log = box.querySelector('.asis-log');
  function say(txt, who, link) { var p = document.createElement('p'); p.className = who; p.textContent = txt; if (link) { var a = document.createElement('a'); a.href = link[0]; a.textContent = link[1]; p.appendChild(document.createTextNode(' ')); p.appendChild(a); } log.appendChild(p); log.scrollTop = log.scrollHeight; }
  function answer(q) {
    say(q, 'me'); var n = norm(q), best = null, score = 0;
    F.forEach(function (f) { var s = 0; f.k.forEach(function (k) { if (n.indexOf(norm(k)) >= 0) s += norm(k).length; }); if (s > score) { score = s; best = f; } });
    if (best) say(best.a, 'bot', [location.pathname.indexOf('/defensa/') >= 0 ? 'preguntas-frecuentes.html' : 'preguntas-frecuentes.html', 'Ver todas las preguntas']);
    else say('Eso no lo sé y prefiero no inventármelo. Escríbenos y te contestamos en menos de 24 horas.', 'bot', ['contacto.html', 'Ir al formulario']);
  }
  F.slice(0, 5).forEach(function (f) { var c = document.createElement('button'); c.type = 'button'; c.textContent = f.q; c.addEventListener('click', function () { answer(f.q); }); box.querySelector('.asis-chips').appendChild(c); });
  box.querySelector('.asis-form').addEventListener('submit', function (e) { e.preventDefault(); var i = box.querySelector('#asis-q'); if (i.value.trim()) { answer(i.value.trim()); i.value = ''; } });
  function toggle(open) { box.hidden = !open; btn.setAttribute('aria-expanded', String(open)); if (open) box.querySelector('#asis-q').focus(); else btn.focus(); }
  btn.addEventListener('click', function () { toggle(box.hidden); });
  box.querySelector('.asis-x').addEventListener('click', function () { toggle(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !box.hidden) toggle(false); });
})();
