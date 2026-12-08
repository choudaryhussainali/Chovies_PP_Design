/* Chovies · Homepage interactions */
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* Announcement rotator */
  const rot = $('[data-rotator]');
  if (rot) {
    const items = $$('p', rot); let i = 0;
    setInterval(() => {
      const cur = items[i]; i = (i + 1) % items.length; const next = items[i];
      cur.classList.remove('is-active'); cur.classList.add('is-leaving');
      next.classList.remove('is-leaving'); next.classList.add('is-active');
      setTimeout(() => cur.classList.remove('is-leaving'), 600);
    }, 4200);
  }

  /* Header shadow */
  const header = $('[data-header]');
  const onScroll = () => header && header.classList.toggle('is-scrolled', window.scrollY > 10);
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  /* Drawers */
  const open = el => { if (!el) return; el.classList.add('is-open'); el.setAttribute('aria-hidden', 'false'); document.body.style.overflow = 'hidden'; };
  const close = el => { if (!el) return; el.classList.remove('is-open'); el.setAttribute('aria-hidden', 'true'); document.body.style.overflow = ''; };
  const menu = $('[data-menu]'), cart = $('[data-cart]');
  $$('[data-menu-open]').forEach(b => b.addEventListener('click', () => open(menu)));
  $$('[data-menu-close]').forEach(b => b.addEventListener('click', () => close(menu)));
  $$('[data-cart-open]').forEach(b => b.addEventListener('click', () => open(cart)));
  $$('[data-cart-close]').forEach(b => b.addEventListener('click', () => close(cart)));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { close(menu); close(cart); } });

  /* Age tabs */
  const tabs = $$('.h-tab'), panels = $$('.h-panel');
  const select = n => {
    tabs.forEach((t, k) => { const on = k === n; t.classList.toggle('is-active', on); t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; });
    panels.forEach((p, k) => { const on = k === n; p.classList.toggle('is-active', on); p.hidden = !on; });
  };
  tabs.forEach((t, k) => {
    t.addEventListener('click', () => select(k));
    t.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        const n = (k + (e.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
        select(n); tabs[n].focus();
      }
    });
  });

  /* Accordion: one open at a time */
  $$('[data-accordion]').forEach(acc => {
    const items = $$('details', acc);
    items.forEach(d => d.addEventListener('toggle', () => { if (d.open) items.forEach(o => { if (o !== d) o.open = false; }); }));
  });

  /* Drag to scroll (video reel) */
  $$('[data-drag]').forEach(el => {
    let down = false, sx = 0, sl = 0;
    el.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; down = true; sx = e.clientX; sl = el.scrollLeft; el.style.cursor = 'grabbing'; });
    window.addEventListener('pointerup', () => { down = false; el.style.cursor = ''; });
    el.addEventListener('pointermove', e => { if (down) el.scrollLeft = sl - (e.clientX - sx); });
  });

  /* Reveal on scroll */
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('is-visible'); io.unobserve(e.target);
  }), { threshold: .15, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal').forEach(el => io.observe(el));

  /* Statement lines light up one by one */
  const lines = $$('[data-line]');
  const lio = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('is-on'); lio.unobserve(e.target); }
  }), { threshold: .6 });
  lines.forEach((l, k) => { l.style.transitionDelay = (k * 120) + 'ms'; lio.observe(l); });

  /* Email forms */
  $$('[data-newsletter]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    const btn = $('button', f), input = $('input', f);
    btn.textContent = 'You’re on the list ✓'; btn.disabled = true; input.value = ''; input.disabled = true;
  }));
})();
