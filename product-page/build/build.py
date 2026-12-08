"""Build every Chovies page. Run: python3 build/build.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from layout import announce, header, footer, cart_drawer
import pages_shop, pages_brand, pages_legal

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for mod in (pages_shop, pages_brand, pages_legal):
    for fn, f in mod.PAGES.items():
        open(os.path.join(P, fn), "w").write(f())
        print("wrote", fn)

def swap(s, start, end, new, keep_end=True):
    a = s.index(start); b = s.index(end, a)
    return s[:a] + new.strip("\n") + "\n\n  " + (s[b:] if keep_end else s[b + len(end):])

# Homepage: shared header, footer, cart drawer and scripts
f = os.path.join(P, "index.html"); s = open(f).read()
s = swap(s, "<!-- Header -->", "<main>", header().strip())
s = swap(s, "<!-- ============ FOOTER ============ -->", '<script src="home.js', footer().strip() + "\n" + cart_drawer())
if "site.css" not in s:
    s = s.replace('<link rel="stylesheet" href="home.css?v=pack3" />', '<link rel="stylesheet" href="home.css?v=pack3" />\n  <link rel="stylesheet" href="site.css?v=1" />')
if "cart.js" not in s:
    s = s.replace('<script src="home.js?v=20261208b" defer></script>', '<script src="home.js?v=20261208b" defer></script>\n  <script src="cart.js?v=1" defer></script>')
s = s.replace('<a href="#" class="link-arrow">Contact us', '<a href="contact.html" class="link-arrow">Contact us')
s = s.replace('href="product.html" class="h-pack__cta">Start the trial', 'href="product.html" class="h-pack__cta">Start the trial')
open(f, "w").write(s); print("updated index.html")

# Product page
f = os.path.join(P, "product.html"); s = open(f).read()
s = swap(s, "<!-- Announcement -->", "<main>", (announce() + header()).strip())
s = swap(s, "<!-- ============ FOOTER ============ -->", "<!-- Sticky ATC -->", footer().strip())
s = swap(s, "<!-- Cart drawer -->", "<!-- Video modal -->", "<!-- Cart drawer -->\n" + cart_drawer())
if "site.css" not in s:
    s = s.replace('<link rel="stylesheet" href="styles.css" />', '<link rel="stylesheet" href="styles.css" />\n  <link rel="stylesheet" href="site.css?v=1" />')
s = re.sub(r'<script src="script\.js\?v=[^"]*"></script>', '<script src="cart.js?v=1"></script>\n  <script src="script.js?v=shop1"></script>', s)
s = s.replace('<script src="cart.js?v=1"></script>\n  <script src="cart.js?v=1"></script>', '<script src="cart.js?v=1"></script>')
open(f, "w").write(s); print("updated product.html")
