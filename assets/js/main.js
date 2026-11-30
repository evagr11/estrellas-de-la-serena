// Estrellas de La Serena · comportamiento común a todas las páginas
(() => {
  const header = document.getElementById('header');
  if (header && header.classList.contains('is-over')) {
    const onScroll = () => header.classList.toggle('is-fixed', window.scrollY > 60);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
  const burger = document.getElementById('burger');
  const menu = document.getElementById('menu');
  if (burger && menu) {
    burger.addEventListener('click', () => {
      const open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', String(open));
    });
  }
  // Mapa de Google: solo se carga si la persona lo pide (rendimiento y privacidad)
  document.querySelectorAll('[data-map]').forEach((box) => {
    const btn = box.querySelector('button');
    if (!btn) return;
    btn.addEventListener('click', () => {
      const f = document.createElement('iframe');
      f.src = box.dataset.map;
      f.title = 'Mapa del punto de encuentro';
      f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      box.replaceChildren(f);
    });
  });
  // Formulario de contacto (simulado: no se envía a ningún servidor)
  const cf = document.getElementById('contact-form');
  if (cf) {
    cf.addEventListener('submit', (e) => {
      e.preventDefault();
      const err = cf.querySelector('.err');
      const name = cf.querySelector('#c-name').value.trim();
      const mail = cf.querySelector('#c-mail').value.trim();
      const msg = cf.querySelector('#c-msg').value.trim();
      const ok = cf.querySelector('#c-priv').checked;
      const problem = !name ? 'Escribe tu nombre.' : !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail) ? 'Revisa el correo electrónico.' : !msg ? 'Escribe tu mensaje.' : !ok ? 'Marca que has leído la política de privacidad.' : '';
      err.textContent = problem;
      if (problem) return;
      const box = document.createElement('div');
      box.className = 'ok';
      box.setAttribute('role', 'status');
      const h = document.createElement('h3'); h.textContent = 'Mensaje recibido';
      const p = document.createElement('p'); p.textContent = 'Gracias, ' + name + '. Te contestamos en menos de 24 horas a ' + mail + '.';
      box.append(h, p);
      cf.replaceWith(box);
    });
  }
  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
