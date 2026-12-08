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

  /* Video slider: native scroll + snap (smooth on touch), arrows, progress, mouse drag */
  $$('[data-slider]').forEach(root => {
    const track = $('[data-slider-track]', root);
    const section = root.closest('section');
    const prev = $('[data-slider-prev]', section), next = $('[data-slider-next]', section);
    const bar = $('[data-slider-bar]', root);
    if (!track) return;
    const cards = () => $$('.h-vid', track);
    const step = () => { const c = cards(); if (c.length < 2) return track.clientWidth; return c[1].offsetLeft - c[0].offsetLeft; };
    const maxScroll = () => Math.max(0, track.scrollWidth - track.clientWidth);
    const go = dir => {
      const per = Math.max(1, Math.floor((track.clientWidth - 40) / step()));
      track.scrollBy({ left: dir * step() * per, behavior: 'smooth' });
    };
    const update = () => {
      const max = maxScroll(), x = track.scrollLeft;
      if (prev) prev.disabled = x <= 2;
      if (next) next.disabled = x >= max - 2;
      if (bar) {
        const ratio = Math.min(1, track.clientWidth / track.scrollWidth);
        const pct = max ? x / max : 0;
        bar.style.width = (ratio * 100) + '%';
        bar.style.transform = `translateX(${pct * (1 / ratio - 1) * 100}%)`;
      }
    };
    track.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    if (prev) prev.addEventListener('click', () => go(-1));
    if (next) next.addEventListener('click', () => go(1));
    track.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    });

    // Mouse drag (touch keeps native scrolling); snaps to the nearest card on release
    let down = false, moved = false, sx = 0, sl = 0;
    track.addEventListener('pointerdown', e => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      down = true; moved = false; sx = e.clientX; sl = track.scrollLeft;
    });
    window.addEventListener('pointermove', e => {
      if (!down) return;
      const dx = e.clientX - sx;
      if (!moved && Math.abs(dx) > 5) { moved = true; track.classList.add('is-dragging'); }
      if (moved) track.scrollLeft = sl - dx;
    });
    const release = () => {
      if (!down) return; down = false;
      if (!moved) return;
      const s = step(), first = cards()[0];
      const pad = parseFloat(getComputedStyle(track).scrollPaddingLeft) || 0;
      const base = first ? first.offsetLeft - pad : 0;
      const target = Math.round((track.scrollLeft - base) / s) * s + base;
      track.classList.remove('is-dragging');
      track.scrollTo({ left: Math.max(0, Math.min(maxScroll(), target)), behavior: 'smooth' });
    };
    window.addEventListener('pointerup', release);
    window.addEventListener('pointercancel', release);
    track.addEventListener('click', e => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    update();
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
