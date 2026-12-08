import os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f = os.path.join(P, 'script.js')
s = open(f).read()
if 'window.ChoviesCart' not in s:
    a = s.index('  /* ---------- Pricing ---------- */')
    b = s.index('  /* ---------- Sticky add to cart ---------- */')
    new = '''  /* ---------- Pricing (packs + subscribe & save, shared cart in cart.js) ---------- */
  const C = window.ChoviesCart;
  const PER_DAY = { trial: '£1.14 a day', p30: '83p a day', p60: '75p a day' };
  const state = { pack: 'p30', plan: 'sub', qty: 1 };
  const subPlan = $('.plan input[value="sub"]'), oncePlan = $('.plan input[value="once"]');
  const unitPrice = () => { const p = C.CATALOG[state.pack].price; return state.plan === 'sub' ? +(p * (1 - C.SUB_OFF)).toFixed(2) : p; };
  const render = () => {
    const p = C.CATALOG[state.pack];
    const canSub = p.subscribable;
    subPlan.disabled = !canSub; subPlan.closest('.plan').classList.toggle('is-disabled', !canSub);
    if (!canSub && state.plan === 'sub') { state.plan = 'once'; oncePlan.checked = true; }
    $$('.plan').forEach(pl => pl.classList.toggle('is-active', pl.querySelector('input').checked));
    $('[data-price-sub]').textContent = canSub ? money(p.price * (1 - C.SUB_OFF)) : 'Not available';
    $('[data-price-compare]').textContent = canSub ? money(p.price) : '';
    $('[data-price-once]').textContent = money(p.price);
    $('[data-atc-price]').textContent = money(unitPrice() * state.qty);
    $('[data-sticky-price]').textContent = money(unitPrice());
    $('[data-per-gummy]').textContent = PER_DAY[state.pack];
    const stickyLabel = $('.sticky-atc__info span');
    stickyLabel.lastChild.textContent = state.plan === 'sub' ? ' · Subscribe & save' : ' · One-time';
  };
  $$('.bundle').forEach(b => b.addEventListener('click', () => {
    $$('.bundle').forEach(x => { x.classList.remove('is-active'); x.setAttribute('aria-checked', 'false'); });
    b.classList.add('is-active'); b.setAttribute('aria-checked', 'true');
    state.pack = b.dataset.pack; render();
  }));
  $$('.plan input').forEach(inp => inp.addEventListener('change', () => { state.plan = inp.value; render(); }));
  const qtyInput = $('[data-qty-input]');
  $$('[data-qty]').forEach(b => b.addEventListener('click', () => {
    state.qty = Math.max(1, Math.min(10, state.qty + +b.dataset.qty)); qtyInput.value = state.qty; render();
  }));
  qtyInput.addEventListener('change', () => {
    state.qty = Math.max(1, Math.min(10, parseInt(qtyInput.value, 10) || 1)); qtyInput.value = state.qty; render();
  });
  render();

  /* ---------- Cart ---------- */
  const toast = $('[data-toast]');
  let toastT;
  const showToast = msg => { toast.textContent = msg; toast.classList.add('is-visible'); clearTimeout(toastT); toastT = setTimeout(() => toast.classList.remove('is-visible'), 2400); };
  $$('[data-add-to-cart]').forEach(btn => btn.addEventListener('click', () => {
    C.add(state.pack, state.plan, state.qty);
    const label = btn.querySelector('span') || btn;
    const prev = label.textContent; label.textContent = 'Added!';
    setTimeout(() => { label.textContent = prev; }, 1400);
    setTimeout(() => openDrawer(cart), 350);
  }));

'''
    s = s[:a] + new + s[b:]
    s = s.replace("const money = n => '$' + n.toFixed(2);", "const money = n => '£' + n.toFixed(2);", 1)
    s = s.replace("You’re on the list. Sweet dreams!", "You’re on the list. Welcome!")
    open(f, 'w').write(s)
print('ok', '$' in s.replace('${', ''))
