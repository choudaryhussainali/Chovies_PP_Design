/* Chovies · shared page interactions for shop, collection, journal, FAQ, legal and contact pages */
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* Shop filters + sort */
  const grid = $('[data-grid]');
  const filter = $('[data-filter]');
  if (grid && filter) {
    filter.addEventListener('click', e => {
      const c = e.target.closest('.chip'); if (!c) return;
      $$('.chip', filter).forEach(x => x.classList.toggle('is-on', x === c));
      const f = c.dataset.f;
      $$('.shop-card', grid).forEach(card => { card.hidden = f !== 'all' && !card.dataset.cat.split(' ').includes(f); });
    });
    const sort = $('[data-sort]');
    const original = $$('.shop-card', grid);
    sort && sort.addEventListener('change', () => {
      const v = sort.value;
      const list = v === 'featured' ? original : [...original].sort((a, b) => (v === 'low' ? 1 : -1) * (+a.dataset.price - +b.dataset.price));
      list.forEach(el => grid.appendChild(el));
    });
  }

  /* Journal filter */
  const pf = $('[data-filter-posts]');
  if (pf) pf.addEventListener('click', e => {
    const c = e.target.closest('.chip'); if (!c) return;
    $$('.chip', pf).forEach(x => x.classList.toggle('is-on', x === c));
    $$('.post[data-cat]').forEach(p => { p.hidden = c.dataset.f !== 'all' && p.dataset.cat !== c.dataset.f; });
  });

  /* FAQ search */
  const fs = $('[data-faq-search]');
  if (fs) fs.addEventListener('input', () => {
    const q = fs.value.trim().toLowerCase(); let any = false;
    $$('.faq-group').forEach(g => {
      let n = 0;
      $$('details', g).forEach(d => { const hit = !q || d.textContent.toLowerCase().includes(q); d.hidden = !hit; if (hit) n++; if (q && hit) d.open = false; });
      g.hidden = n === 0; if (n) any = true;
    });
    $('[data-faq-empty]').hidden = any;
  });

  /* Scroll spy for side navs */
  $$('[data-spy]').forEach(nav => {
    const links = $$('a[href^="#"]', nav);
    const targets = links.map(a => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (!en.isIntersecting) return;
        links.forEach(a => a.classList.toggle('is-on', a.getAttribute('href') === '#' + en.target.id));
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    targets.forEach(t => io.observe(t));
  });

  /* Contact form (design prototype) */
  const cf = $('[data-contact]');
  if (cf) cf.addEventListener('submit', e => {
    e.preventDefault();
    $('[data-contact-ok]', cf).hidden = false; $('button[type=submit]', cf).disabled = true; cf.reset();
  });
})();
