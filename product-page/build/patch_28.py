"""Switch pack lineup to 28-Chovies packs: 1 pack (28) and 2 packs (56)."""
import os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = [
    # cart catalogue
    ("p30:   { name: '30-day pack', sub: '30 Chovies'", "p30:   { name: '1 pack', sub: '28 Chovies'"),
    ("p60:   { name: '60-day pack', sub: '60 Chovies'", "p60:   { name: '2 packs', sub: '56 Chovies'"),
    ("'Every 30 days · save 15%'", "'Every 28 days · save 15%'"),
    # product script
    ("p30: '83p a day', p60: '75p a day'", "p30: '89p a day', p60: '80p a day'"),
    # shop data
    ('"The everyday", "30-day pack", "One Chovies a day for a month of school mornings.", 24.99, "83p a day"', '"The everyday", "1 pack · 28 Chovies", "One Chovies a day for four weeks of school mornings.", 24.99, "89p a day"'),
    ('"For families", "60-day pack", "Our best value, for loyal fans and siblings.", 44.99, "75p a day"', '"For families", "2 packs · 56 Chovies", "Our best value, for loyal fans and siblings.", 44.99, "80p a day"'),
    ('<span role="columnheader" class="is-hl">30-day pack</span><span role="columnheader">60-day pack</span>', '<span role="columnheader" class="is-hl">1 pack</span><span role="columnheader">2 packs</span>'),
    ('<span role="rowheader">Chovies</span><span>7</span><span class="is-hl">30</span><span>60</span>', '<span role="rowheader">Chovies</span><span>7</span><span class="is-hl">28</span><span>56</span>'),
    ('<span class="is-hl">83p</span><span>75p</span>', '<span class="is-hl">89p</span><span>80p</span>'),
    ("Every pack has the same Chovies inside. The only difference is how many mornings it covers.", "Every pack has 28 Chovies inside, one for each morning. Choose one pack or two."),
    ("A fresh pack every 30 days.", "A fresh pack every 28 days."),
    ("7-day trial, 30-day and 60-day packs, subscribe and save 15%.", "7-day trial and 28-Chovies packs, subscribe and save 15%."),
    ("A fresh pack every 30 days, 15% off every delivery", "A fresh pack every 28 days, 15% off every delivery"),
    ("<h3>Pick your pack</h3><p>30 or 60 days. Both are 15% off when you subscribe.</p>", "<h3>Pick one pack or two</h3><p>Each pack holds 28 Chovies. Both options are 15% off when you subscribe.</p>"),
    ("<h3>We deliver every 30 days</h3>", "<h3>We deliver every 28 days</h3>"),
    ("On the day you order, then every 30 days.", "On the day you order, then every 28 days."),
    ("Can I switch between 30 and 60 days?", "Can I switch between one and two packs?"),
    ("save 15% on every 30-day or 60-day pack.", "save 15% on every pack of 28 Chovies."),
    ("receive a new pack every 30 days", "receive new packs every 28 days"),
    ("on your billing date, every 30 days.", "on your billing date, every 28 days."),
    ("Save 15% with a delivery every 30 days.", "Save 15% with a delivery every 28 days."),
    ("How many should my child have?", "How many should my child have?"),
    # homepage pack cards
    ("<h3>30-day pack</h3>", "<h3>1 pack</h3>"),
    ("<p>One Chovies a day for a month of school mornings.</p>", "<p>28 Chovies, one for each morning of four school weeks.</p>"),
    ("30 Chovies, one a day</li>", "28 Chovies, one a day</li>"),
    ("<b>£24.99</b><span>83p a day</span>", "<b>£24.99</b><span>89p a day</span>"),
    ("Choose 30 days<svg", "Choose 1 pack<svg"),
    ("<h3>60-day pack</h3>", "<h3>2 packs</h3>"),
    ("60 Chovies, one a day</li>", "56 Chovies, one a day</li>"),
    ("10% less than two 30-day packs</li>", "10% less than buying two single packs</li>"),
    ("<b>£44.99</b><span>75p a day</span>", "<b>£44.99</b><span>80p a day</span>"),
    ("Choose 60 days<svg", "Choose 2 packs<svg"),
    # product page
    ('<span class="muted" data-per-gummy>83p a day</span>', '<span class="muted" data-per-gummy>89p a day</span>'),
    ('<span class="bundle__qty">30 days</span><span class="bundle__sub">£24.99</span>', '<span class="bundle__qty">1 pack</span><span class="bundle__sub">28 Chovies · £24.99</span>'),
    ('<span class="bundle__qty">60 days</span><span class="bundle__sub">Best value · £44.99</span>', '<span class="bundle__qty">2 packs</span><span class="bundle__sub">56 Chovies · £44.99</span>'),
    ('<span class="bundle__qty">7 days</span><span class="bundle__sub">Trial · £7.99</span>', '<span class="bundle__qty">Trial</span><span class="bundle__sub">7 Chovies · £7.99</span>'),
    ("Delivered every 30 days</li>", "Delivered every 28 days</li>"),
    ("You'll get a fresh bag every 30 days at 20% off with free shipping.", "You'll get a fresh pack of 28 Chovies every 28 days at 15% off."),
]
files = ["index.html", "product.html", "cart.js", "script.js", "build/pages_shop.py", "build/pages_brand.py", "build/pages_legal.py", "build/patch_script.py"]
hits = {a: 0 for a, _ in R}
for fn in files:
    f = os.path.join(P, fn); s = open(f).read()
    for a, b in R:
        if a in s: hits[a] += s.count(a); s = s.replace(a, b)
    open(f, "w").write(s)
for a, n in hits.items():
    if n == 0: print("NO HIT:", a[:80])
