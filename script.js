/* Chovies · Kid’s Brain Health Chovies product page interactions */
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const money = n => '$' + n.toFixed(2);

  /* ---------- Announcement rotator ---------- */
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

  /* ---------- Header shadow ---------- */
  const header = $('[data-header]');
  const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 10);
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------- Drawers ---------- */
  const openDrawer = el => { el.classList.add('is-open'); el.setAttribute('aria-hidden', 'false'); document.body.style.overflow = 'hidden'; };
  const closeDrawer = el => { el.classList.remove('is-open'); el.setAttribute('aria-hidden', 'true'); document.body.style.overflow = ''; };
  const menu = $('[data-menu]'), cart = $('[data-cart]'), modal = $('[data-modal]');
  $$('[data-menu-open]').forEach(b => b.addEventListener('click', () => openDrawer(menu)));
  $$('[data-menu-close]').forEach(b => b.addEventListener('click', () => closeDrawer(menu)));
  $$('[data-cart-open]').forEach(b => b.addEventListener('click', () => openDrawer(cart)));
  $$('[data-cart-close]').forEach(b => b.addEventListener('click', () => closeDrawer(cart)));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') [menu, cart, modal].forEach(closeDrawer); });

  /* ---------- Gallery ---------- */
  const gallery = $('[data-gallery]');
  const mainImg = $('[data-gallery-main]');
  const mainWrap = $('[data-zoom]');
  const info = $('[data-gallery-info]');
  const thumbs = $$('.thumb', gallery);
  let gi = 0;
  const show = idx => {
    gi = (idx + thumbs.length) % thumbs.length;
    const t = thumbs[gi];
    thumbs.forEach(x => x.classList.toggle('is-active', x === t));
    mainWrap.classList.remove('is-zoomed');
    if (t.hasAttribute('data-info')) { info.hidden = false; return; }
    info.hidden = true;
    if (mainImg.getAttribute('src') === t.dataset.src) return;
    mainImg.classList.add('is-fading');
    setTimeout(() => { mainImg.src = t.dataset.src; mainImg.onload = () => mainImg.classList.remove('is-fading'); }, 180);
  };
  thumbs.forEach((t, idx) => t.addEventListener('click', () => show(idx)));
  $('[data-gallery-prev]').addEventListener('click', () => show(gi - 1));
  $('[data-gallery-next]').addEventListener('click', () => show(gi + 1));

  // Zoom: click to toggle, follow pointer
  mainWrap.addEventListener('click', e => {
    if (!info.hidden) return;
    mainWrap.classList.toggle('is-zoomed');
    moveZoom(e);
  });
  const moveZoom = e => {
    if (!mainWrap.classList.contains('is-zoomed')) { mainImg.style.transformOrigin = ''; return; }
    const r = mainWrap.getBoundingClientRect();
    mainImg.style.transformOrigin = `${((e.clientX - r.left) / r.width) * 100}% ${((e.clientY - r.top) / r.height) * 100}%`;
  };
  mainWrap.addEventListener('mousemove', moveZoom);
  mainWrap.addEventListener('mouseleave', () => mainWrap.classList.remove('is-zoomed'));

  // Swipe on touch
  let sx = null;
  mainWrap.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
  mainWrap.addEventListener('touchend', e => {
    if (sx === null) return; const dx = e.changedTouches[0].clientX - sx;
    if (Math.abs(dx) > 40) show(gi + (dx < 0 ? 1 : -1)); sx = null;
  });

  /* ---------- Pricing ---------- */
  const BASE = 34, SUB_OFF = 0.20, GUMMIES = 28;
  const state = { bags: 1, off: 0, plan: 'sub', qty: 1 };
  const unitPrice = () => {
    const bundle = BASE * state.bags * (1 - state.off / 100);
    return state.plan === 'sub' ? bundle * (1 - SUB_OFF) : bundle;
  };
  const render = () => {
    const bundle = BASE * state.bags * (1 - state.off / 100);
    const sub = bundle * (1 - SUB_OFF);
    $('[data-price-sub]').textContent = money(sub);
    $('[data-price-compare]').textContent = money(BASE * state.bags);
    $('[data-price-once]').textContent = money(bundle);
    const total = unitPrice() * state.qty;
    $('[data-atc-price]').textContent = money(total);
    $('[data-sticky-price]').textContent = money(unitPrice());
    $('[data-per-gummy]').textContent = money(unitPrice() / (GUMMIES * state.bags)) + ' per gummy';
    const stickyLabel = $('.sticky-atc__info span');
    stickyLabel.lastChild.textContent = state.plan === 'sub' ? ' · Subscribe & save' : ' · One-time';
  };
  $$('.bundle').forEach(b => b.addEventListener('click', () => {
    $$('.bundle').forEach(x => { x.classList.remove('is-active'); x.setAttribute('aria-checked', 'false'); });
    b.classList.add('is-active'); b.setAttribute('aria-checked', 'true');
    state.bags = +b.dataset.bags; state.off = +b.dataset.off; render();
  }));
  $$('.plan input').forEach(inp => inp.addEventListener('change', () => {
    $$('.plan').forEach(p => p.classList.toggle('is-active', p.contains(inp) && inp.checked));
    state.plan = inp.value; render();
  }));
  const qtyInput = $('[data-qty-input]');
  $$('[data-qty]').forEach(b => b.addEventListener('click', () => {
    state.qty = Math.max(1, Math.min(10, state.qty + +b.dataset.qty)); qtyInput.value = state.qty; render();
  }));
  qtyInput.addEventListener('change', () => {
    state.qty = Math.max(1, Math.min(10, parseInt(qtyInput.value, 10) || 1)); qtyInput.value = state.qty; render();
  });
  render();

  /* ---------- Cart ---------- */
  const cartItems = [];
  const FREE_SHIP = 60;
  const toast = $('[data-toast]');
  let toastT;
  const showToast = msg => { toast.textContent = msg; toast.classList.add('is-visible'); clearTimeout(toastT); toastT = setTimeout(() => toast.classList.remove('is-visible'), 2400); };
  const renderCart = () => {
    const wrap = $('[data-cart-items]');
    const count = cartItems.reduce((a, c) => a + c.qty, 0);
    const total = cartItems.reduce((a, c) => a + c.qty * c.price, 0);
    const countEl = $('[data-cart-count]');
    countEl.textContent = count; countEl.classList.remove('bump'); void countEl.offsetWidth; countEl.classList.add('bump');
    $('[data-cart-total]').textContent = money(total);
    const left = Math.max(0, FREE_SHIP - total);
    $('[data-ship-text]').textContent = left > 0 ? `You're ${money(left)} away from free shipping` : 'Yay! You’ve unlocked free shipping';
    $('[data-ship-bar]').style.width = Math.min(100, (total / FREE_SHIP) * 100) + '%';
    if (!cartItems.length) {
      wrap.innerHTML = '<div class="cart-empty"><svg><use href="#i-cloud"/></svg><p>Your cart is as light as a cloud.</p></div>';
      return;
    }
    wrap.innerHTML = cartItems.map((c, i) => `
      <div class="cart-item">
        <img src="https://d8j0ntlcm91z4.cloudfront.net/user_37yCYGC6O0lUVz3MKHk444xou91/hf_20261208_102246_0e821c13-1939-40fc-aa02-fa7330c985a5.png" alt="" />
        <div class="cart-item__info">
          <b>Kid’s Brain Health Chovies</b>
          <span>${c.bags} bag${c.bags > 1 ? 's' : ''} · ${c.plan === 'sub' ? 'Every 30 days' : 'One-time'}</span>
          <span>Qty ${c.qty}</span>
          <button class="cart-item__remove" data-remove="${i}">Remove</button>
        </div>
        <span class="cart-item__price">${money(c.qty * c.price)}</span>
      </div>`).join('');
  };
  $('[data-cart-items]').addEventListener('click', e => {
    const r = e.target.closest('[data-remove]'); if (!r) return;
    cartItems.splice(+r.dataset.remove, 1); renderCart();
  });
  $$('[data-add-to-cart]').forEach(btn => btn.addEventListener('click', () => {
    const key = `${state.bags}-${state.plan}`;
    const existing = cartItems.find(c => c.key === key);
    if (existing) existing.qty += state.qty;
    else cartItems.push({ key, bags: state.bags, plan: state.plan, qty: state.qty, price: unitPrice() });
    renderCart();
    const label = btn.querySelector('span') || btn;
    const prev = label.textContent; label.textContent = 'Added!';
    setTimeout(() => { label.textContent = prev; }, 1400);
    setTimeout(() => openDrawer(cart), 350);
  }));
  renderCart();
  $('[data-cart-count]').classList.remove('bump');

  /* ---------- Sticky add to cart ---------- */
  const sticky = $('[data-sticky-atc]');
  const atc = $('.atc-row');
  const footer = $('.footer');
  let atcGone = false, footerIn = false;
  const updSticky = () => { const v = atcGone && !footerIn; sticky.classList.toggle('is-visible', v); sticky.setAttribute('aria-hidden', String(!v)); };
  new IntersectionObserver(([e]) => { atcGone = !e.isIntersecting && e.boundingClientRect.top < 0; updSticky(); }).observe(atc);
  new IntersectionObserver(([e]) => { footerIn = e.isIntersecting; updSticky(); }).observe(footer);

  $$('[data-scroll-buy]').forEach(a => a.addEventListener('click', e => {
    e.preventDefault();
    const y = $('.buybox').getBoundingClientRect().top + window.scrollY - 90;
    window.scrollTo({ top: y, behavior: 'smooth' });
  }));

  /* ---------- Accordions: one open at a time per group ---------- */
  $$('[data-accordion]').forEach(acc => {
    $$('details', acc).forEach(d => d.addEventListener('toggle', () => {
      if (d.open) $$('details', acc).forEach(o => { if (o !== d) o.open = false; });
    }));
  });

  /* ---------- Ingredients carousel ---------- */
  const car = $('[data-carousel]');
  if (car) {
    const track = $('[data-carousel-track]', car);
    const prev = $('[data-carousel-prev]', car), next = $('[data-carousel-next]', car);
    const dotsWrap = $('[data-carousel-dots]');
    const cards = $$('.ing-card', track);
    const step = () => cards[0].getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap || 24);
    const pages = () => Math.max(1, Math.round((track.scrollWidth - track.clientWidth) / step()) + 1);
    const buildDots = () => {
      dotsWrap.innerHTML = '';
      for (let i = 0; i < pages(); i++) {
        const d = document.createElement('button'); d.setAttribute('aria-label', `Go to slide ${i + 1}`);
        d.addEventListener('click', () => track.scrollTo({ left: i * step() })); dotsWrap.appendChild(d);
      }
      upd();
    };
    const upd = () => {
      const idx = Math.round(track.scrollLeft / step());
      $$('button', dotsWrap).forEach((d, i) => d.classList.toggle('is-active', i === idx));
      prev.disabled = track.scrollLeft < 5;
      next.disabled = track.scrollLeft > track.scrollWidth - track.clientWidth - 5;
    };
    prev.addEventListener('click', () => track.scrollBy({ left: -step() }));
    next.addEventListener('click', () => track.scrollBy({ left: step() }));
    track.addEventListener('scroll', () => requestAnimationFrame(upd), { passive: true });
    window.addEventListener('resize', buildDots);
    buildDots();
  }

  /* ---------- Drag-to-scroll (videos) ---------- */
  $$('[data-drag-scroll]').forEach(row => {
    let down = false, startX = 0, startL = 0, moved = false;
    row.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; down = true; moved = false; startX = e.clientX; startL = row.scrollLeft; });
    window.addEventListener('pointermove', e => { if (!down) return; const dx = e.clientX - startX; if (Math.abs(dx) > 5) { moved = true; row.classList.add('is-dragging'); } row.scrollLeft = startL - dx; });
    window.addEventListener('pointerup', () => { down = false; row.classList.remove('is-dragging'); });
    row.addEventListener('click', e => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
  });

  /* ---------- Video modal ---------- */
  $$('[data-video]').forEach(v => v.addEventListener('click', () => openDrawer(modal)));
  $$('[data-modal-close]').forEach(b => b.addEventListener('click', () => closeDrawer(modal)));

  /* ---------- Reviews: show more ---------- */
  const more = $('[data-reviews-more]');
  more && more.addEventListener('click', () => {
    $$('.review.is-hidden').forEach(r => { r.classList.remove('is-hidden'); requestAnimationFrame(() => r.classList.add('is-visible')); });
    more.remove();
  });

  /* ---------- Count-up stats ---------- */
  const countUp = el => {
    const end = +el.dataset.count, dur = 1400, t0 = performance.now();
    const tick = t => { const p = Math.min(1, (t - t0) / dur); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + (el.dataset.suffix || ''); if (p < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  };

  /* ---------- Reveal on scroll ---------- */
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('is-visible');
    $$('[data-count]', e.target).forEach(countUp);
    io.unobserve(e.target);
  }), { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal').forEach(el => io.observe(el));

  /* ---------- Newsletter ---------- */
  const nl = $('[data-newsletter]');
  nl && nl.addEventListener('submit', e => { e.preventDefault(); nl.reset(); showToast('You’re on the list. Sweet dreams!'); });
})();
