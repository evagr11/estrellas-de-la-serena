/* Tarjeta regalo simulada: valida, calcula el total y muestra el código. Sin datos personales guardados. */
(function () {
  var f = document.getElementById('gift-form'); if (!f) return;
  var $ = function (id) { return document.getElementById(id); };
  function total() { var n = parseInt($('g-ppl').value, 10) || 0; $('g-total').textContent = (n * parseInt($('g-exp').value, 10)) + ' €'; }
  $('g-exp').addEventListener('change', total); $('g-ppl').addEventListener('input', total); total();
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var n = parseInt($('g-ppl').value, 10) || 0;
    var err = (n < 1 || n > 15) ? 'Entre 1 y 15 personas. Para más, mira Grupos.' : !$('g-para').value.trim() ? 'Escribe para quién es la tarjeta.' : !$('g-name').value.trim() ? 'Escribe tu nombre.' : !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test($('g-mail').value) ? 'Revisa el correo electrónico.' : !$('g-priv').checked ? 'Marca que has leído la política de privacidad.' : '';
    $('g-err').textContent = err; if (err) return;
    var code = 'REGALO-' + Math.random().toString(36).slice(2, 7).toUpperCase();
    var box = document.createElement('div'); box.className = 'ok'; box.setAttribute('role', 'status');
    var h = document.createElement('h3'); h.textContent = 'Tarjeta regalo lista';
    var p1 = document.createElement('p'); p1.textContent = 'Código ' + code + ' para ' + $('g-para').value.trim() + ' · ' + n + ' persona(s) · ' + $('g-total').textContent + '.';
    var p2 = document.createElement('p'); p2.textContent = 'Válida 12 meses. Se canjea en el calendario de reservas; si esa noche hay nubes, se cambia de fecha sin perderla. (Pago simulado: caso práctico.)';
    box.append(h, p1, p2); f.replaceWith(box);
  });
})();
