// Estrellas de La Serena · movimiento: aparición al bajar, escena de experiencias, frase que se ilumina y brillo del cursor
(() => {
  const rm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const header = document.getElementById('header');
  const onHead = () => header && header.classList.toggle('is-fixed', scrollY > 40);
  addEventListener('scroll', onHead, { passive: true }); onHead();
  if (rm) return;
  // aparición escalonada
  const sel = 'main .section .container > *, .cards > *, .steps > li, .features .feature, .hang > li, .frame, .split > div > *';
  const els = [...new Set(document.querySelectorAll(sel))].filter((e) => !e.closest('.hero, .banner, .story') && !e.matches('.split, .cards, .hang-wrap') && !e.parentNode.classList.contains('frame'));
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) { const t = x.target; t.classList.add('in'); io.unobserve(t); setTimeout(() => t.classList.remove('rv', 'in'), 1600); } }), { rootMargin: '0px 0px -6% 0px' });
    els.forEach((e) => { const i = [...e.parentNode.children].indexOf(e); e.style.setProperty('--d', (Math.min(i, 5) * 0.08) + 's'); e.classList.add('rv'); io.observe(e); });
  }
  // brillo que sigue al cursor en la portada
  const hero = document.querySelector('.hero'); const glow = hero && hero.querySelector('.glow');
  if (glow) hero.addEventListener('pointermove', (e) => { const r = hero.getBoundingClientRect(); glow.style.setProperty('--mx', (e.clientX - r.left) + 'px'); glow.style.setProperty('--my', (e.clientY - r.top) + 'px'); });
  // escena de las experiencias
  const st = document.querySelector('.story');
  const desk = matchMedia('(min-width:901px)');
  let story = null;
  if (st) {
    const steps = [...st.querySelectorAll('.story-step')], imgs = [...st.querySelectorAll('.plate img')];
    const plate = st.querySelector('.plate'), dial = st.querySelector('.dial'), bar = st.querySelector('.story-bar i');
    let cur = 0;
    story = () => {
      if (!desk.matches) return;
      const r = st.getBoundingClientRect(); const total = st.offsetHeight - innerHeight;
      const p = Math.min(1, Math.max(0, -r.top / total));
      const i = Math.min(steps.length - 1, Math.floor(p * steps.length * 0.999));
      if (i !== cur) { cur = i; steps.forEach((s, k) => s.classList.toggle('on', k === i)); imgs.forEach((m, k) => m.classList.toggle('on', k === i)); }
      plate.style.transform = 'rotate(' + (p * -50).toFixed(2) + 'deg)';
      dial.style.transform = 'rotate(' + (p * 160).toFixed(2) + 'deg)';
      if (bar) bar.style.transform = 'scaleY(' + p.toFixed(3) + ')';
    };
  }
  // frase que se ilumina palabra a palabra
  const fill = document.querySelector('.fill'); let words = [];
  if (fill) {
    const walk = (n) => { [...n.childNodes].forEach((c) => {
      if (c.nodeType === 3) { const f = document.createDocumentFragment(); c.textContent.split(/(\s+)/).forEach((w) => { if (!w) return; if (/^\s+$/.test(w)) f.append(w); else { const s = document.createElement('span'); s.className = 'fw'; s.textContent = w; f.append(s); } }); c.replaceWith(f); }
      else walk(c); }); };
    walk(fill); words = [...fill.querySelectorAll('.fw')];
  }
  const fillUpd = () => { if (!words.length) return; const r = fill.getBoundingClientRect(); const p = Math.min(1, Math.max(0, (innerHeight * 0.85 - r.top) / (r.height + innerHeight * 0.35))); const n = Math.round(p * words.length); words.forEach((w, k) => w.classList.toggle('lit', k < n)); };
  let tick = false;
  const all = () => { tick = false; story && story(); fillUpd(); };
  addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(all); } }, { passive: true });
  addEventListener('resize', all); all();
})();
