/* Chovies · shared cart (all pages). Saved in localStorage so it follows the shopper around the site.
   On Shopify this maps to /cart.js + the cart drawer section; the catalogue below mirrors the planned products. */
(() => {
  const IMG = 'https://d8j0ntlcm91z4.cloudfront.net/user_37yCYGC6O0lUVz3MKHk444xou91/hf_20261208_';
  const CATALOG = {
    trial: { name: '7-day trial', sub: '7 Chovies', price: 7.99, subscribable: false, img: IMG + '071403_e1b22e6a-085f-43b1-af5d-834cb6d38471.png' },
    p30:   { name: '30-day pack', sub: '30 Chovies', price: 24.99, subscribable: true, img: IMG + '102242_fa258744-8dac-4586-8780-ad6b1ec51382.png' },
    p60:   { name: '60-day pack', sub: '60 Chovies', price: 44.99, subscribable: true, img: IMG + '102110_775de574-399c-4cfe-a68a-aa3b2acc6eb7.png' },
    gift:  { name: 'Chovies gift card', sub: 'Sent by email', price: 25.00, subscribable: false, img: IMG + '102245_a8df6491-bbdd-44e7-ba8f-ee54c9c270b4.png' }
  };
  const SUB_OFF = 0.15, FREE_SHIP = 30, SHIP = 3.49, KEY = 'chovies-cart-v1';
  const money = n => '£' + n.toFixed(2);
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  let items = [];
  try { items = JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { items = []; }
  items = items.filter(i => CATALOG[i.id]);

  const unit = i => +(CATALOG[i.id].price * (i.plan === 'sub' ? 1 - SUB_OFF : 1)).toFixed(2);
  const subtotal = () => items.reduce((a, i) => a + unit(i) * i.qty, 0);
  const count = () => items.reduce((a, i) => a + i.qty, 0);
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(items)); } catch (e) {} render(); };

  const api = {
    CATALOG, money, SUB_OFF, FREE_SHIP, SHIP,
    items: () => items.map(i => ({ ...i, ...CATALOG[i.id], unit: unit(i) })),
    subtotal, count,
    add(id, plan = 'once', qty = 1) {
      if (!CATALOG[id]) return;
      if (!CATALOG[id].subscribable) plan = 'once';
      const ex = items.find(i => i.id === id && i.plan === plan);
      if (ex) ex.qty = Math.min(10, ex.qty + qty); else items.push({ id, plan, qty });
      save();
    },
    setQty(idx, q) { if (!items[idx]) return; if (q < 1) items.splice(idx, 1); else items[idx].qty = Math.min(10, q); save(); },
    remove(idx) { items.splice(idx, 1); save(); },
    togglePlan(idx) {
      const it = items[idx]; if (!it || !CATALOG[it.id].subscribable) return;
      const plan = it.plan === 'sub' ? 'once' : 'sub';
      const ex = items.findIndex((i, k) => k !== idx && i.id === it.id && i.plan === plan);
      if (ex > -1) { items[ex].qty += it.qty; items.splice(idx, 1); } else it.plan = plan;
      save();
    },
    open() { const d = $('[data-cart]'); if (!d) return; d.classList.add('is-open'); d.setAttribute('aria-hidden', 'false'); document.body.style.overflow = 'hidden'; }
  };
  window.ChoviesCart = api;

  const planLabel = i => i.plan === 'sub' ? 'Every 30 days · save 15%' : (CATALOG[i.id].subscribable ? 'One-time purchase' : CATALOG[i.id].sub);
  const lineHTML = (i, k, big) => {
    const p = CATALOG[i.id];
    return `<div class="cart-line${big ? ' cart-line--page' : ''}">
      <img src="${p.img}" alt="" loading="lazy" />
      <div class="cart-line__info">
        <b>${p.name}</b>
        <span>${planLabel(i)}</span>
        ${big && p.subscribable ? `<button class="cart-line__switch" data-cl-plan="${k}">${i.plan === 'sub' ? 'Switch to one-time' : 'Subscribe &amp; save 15%'}</button>` : ''}
        <div class="cart-line__row">
          <div class="mini-qty" aria-label="Quantity"><button data-cl-qty="${k}" data-d="-1" aria-label="Decrease"><svg><use href="#i-minus"/></svg></button><span>${i.qty}</span><button data-cl-qty="${k}" data-d="1" aria-label="Increase"><svg><use href="#i-plus"/></svg></button></div>
          <button class="cart-line__remove" data-cl-remove="${k}">Remove</button>
        </div>
      </div>
      <div class="cart-line__price">${i.plan === 'sub' ? `<s>${money(p.price * i.qty)}</s>` : ''}<b>${money(unit(i) * i.qty)}</b></div>
    </div>`;
  };
  const emptyHTML = '<div class="cart-empty"><svg><use href="#i-cloud"/></svg><p>Your cart is as light as a cloud.</p><a href="shop.html" class="btn btn--primary">Shop Chovies <svg><use href="#i-arrow"/></svg></a></div>';

  function render() {
    const st = subtotal(), left = Math.max(0, FREE_SHIP - st), pct = Math.min(100, st / FREE_SHIP * 100);
    const shipMsg = !items.length ? `Free UK delivery on orders over ${money(FREE_SHIP)}` : left > 0 ? `You're ${money(left)} away from free UK delivery` : 'You’ve unlocked free UK delivery';
    $$('[data-cart-count]').forEach(el => { el.textContent = count(); });
    $$('[data-ship-text]').forEach(el => { el.textContent = shipMsg; });
    $$('[data-ship-bar]').forEach(el => { el.style.width = pct + '%'; });
    $$('[data-cart-total]').forEach(el => { el.textContent = money(st); });
    $$('[data-cart-items]').forEach(w => { w.innerHTML = items.length ? items.map((i, k) => lineHTML(i, k, false)).join('') : emptyHTML; });
    const page = $('[data-cart-page]');
    if (page) {
      const has = items.length > 0;
      page.classList.toggle('is-empty', !has);
      $('[data-cart-lines]', page).innerHTML = has ? items.map((i, k) => lineHTML(i, k, true)).join('') : emptyHTML;
      const ship = !has ? 0 : (left > 0 ? SHIP : 0);
      const saved = items.reduce((a, i) => a + (CATALOG[i.id].price - unit(i)) * i.qty, 0);
      $('[data-sum-sub]', page).textContent = money(st + saved);
      $('[data-sum-ship]', page).textContent = !has ? '—' : ship ? money(ship) : 'Free';
      $('[data-sum-save]', page).textContent = saved > 0 ? '−' + money(saved) : '£0.00';
      $('[data-sum-save-row]', page).hidden = saved <= 0;
      $('[data-sum-total]', page).textContent = money(st + ship);
      $$('[data-cart-count-label]').forEach(el => { el.textContent = count() === 1 ? '1 item' : count() + ' items'; });
    }
  }

  document.addEventListener('click', e => {
    const add = e.target.closest('[data-add]');
    if (add) {
      e.preventDefault();
      const plan = add.dataset.plan || (add.closest('[data-card]') && $('[data-card-plan].is-on', add.closest('[data-card]')) ? $('[data-card-plan].is-on', add.closest('[data-card]')).dataset.cardPlan : 'once');
      api.add(add.dataset.add, plan, +(add.dataset.qty || 1));
      const lbl = $('span', add) || add, prev = lbl.textContent;
      lbl.textContent = 'Added ✓'; setTimeout(() => { lbl.textContent = prev; }, 1300);
      if (!$('[data-cart-page]')) setTimeout(api.open, 300);
      return;
    }
    const q = e.target.closest('[data-cl-qty]');
    if (q) { const k = +q.dataset.clQty; api.setQty(k, items[k].qty + +q.dataset.d); return; }
    const r = e.target.closest('[data-cl-remove]');
    if (r) { api.remove(+r.dataset.clRemove); return; }
    const p = e.target.closest('[data-cl-plan]');
    if (p) { api.togglePlan(+p.dataset.clPlan); return; }
    const cp = e.target.closest('[data-card-plan]');
    if (cp) {
      const card = cp.closest('[data-card]');
      $$('[data-card-plan]', card).forEach(b => { b.classList.toggle('is-on', b === cp); b.setAttribute('aria-pressed', b === cp); });
      const price = $('[data-card-price]', card);
      if (price) price.textContent = money(CATALOG[card.dataset.card].price * (cp.dataset.cardPlan === 'sub' ? 1 - SUB_OFF : 1));
    }
  });
  window.addEventListener('storage', e => { if (e.key === KEY) { try { items = JSON.parse(e.newValue) || []; } catch (x) { items = []; } render(); } });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', render); else render();
})();
