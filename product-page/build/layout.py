"""Shared layout for every Chovies page (header, footer, drawers, sprite).
Each block maps 1:1 to a Shopify section/snippet later: header.liquid, footer.liquid, cart-drawer.liquid."""
import os

HERE = os.path.dirname(__file__)
IMG = "https://d8j0ntlcm91z4.cloudfront.net/user_37yCYGC6O0lUVz3MKHk444xou91/hf_20261208_"
I = {
    "hero": IMG + "102115_6d0f332a-ba57-45aa-8ac6-06fedda66f69.png",
    "promise": IMG + "102114_43079972-979f-4d07-8003-644f6ae5b155.png",
    "promise_tall": IMG + "102112_35b63462-fda3-4a05-b6d0-f0fd7c6a1398.png",
    "reach": IMG + "102113_ba4c5a0e-88df-42d7-a50e-d9678d92d4b2.png",
    "taste": IMG + "102118_9824f669-a97a-47a2-b4e6-9690f1cbcde1.png",
    "pedestal": IMG + "102110_775de574-399c-4cfe-a68a-aa3b2acc6eb7.png",
    "breakfast": IMG + "102113_acf5fb69-5870-4f8a-b73c-350a1f09f7c3.png",
    "sachet": IMG + "102123_7442a196-02b2-4482-8e1b-326d1dfc633e.png",
    "bag": IMG + "102236_3fd0801b-50b4-4b10-8ecb-f3a3386f290b.png",
    "cloud": IMG + "102245_a8df6491-bbdd-44e7-ba8f-ee54c9c270b4.png",
    "sky": IMG + "102242_fa258744-8dac-4586-8780-ad6b1ec51382.png",
    "pouch": IMG + "102246_0e821c13-1939-40fc-aa02-fa7330c985a5.png",
    "buddy": IMG + "102303_2abd2d11-0bdc-4f37-954d-44ff0cd8d8b4.png",
    "gummies": IMG + "102300_1ddf26e3-a7af-48b1-a26b-9133849d3a48.png",
    "spoon": IMG + "071403_e1b22e6a-085f-43b1-af5d-834cb6d38471.png",
    "family": IMG + "105138_9dcae64d-d770-4c0a-82d9-1b98ac0e6b49.png",
    "algae": IMG + "105141_7b79af33-f238-48b2-a66b-d32beed332cd.png",
    "sachets": IMG + "105142_9d3bd763-b9a4-49f7-926e-f6b79a14eeb7.png",
    "lunchbox": IMG + "105142_191b0fd8-8ac4-42bb-bcae-74d8231af6f8.png",
    "desk": IMG + "105138_988a9d24-6aed-4aa1-b633-71b0d4b1f67a.png",
    "plate": IMG + "073518_7fab6959-99de-4af8-800f-ef7396f6d692.png",
}

EXTRA_ICONS = """
    <symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></symbol>
    <symbol id="i-mail" viewBox="0 0 24 24"><rect x="3.5" y="5.5" width="17" height="13" rx="3" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M4.5 7.5l7.5 6 7.5-6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></symbol>
    <symbol id="i-chat" viewBox="0 0 24 24"><path d="M5 5.5h14a1.5 1.5 0 011.5 1.5v8a1.5 1.5 0 01-1.5 1.5H10l-4.5 3.5V16.5H5A1.5 1.5 0 013.5 15V7A1.5 1.5 0 015 5.5z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></symbol>
    <symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></symbol>
    <symbol id="i-lock" viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="3" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M8.5 10.5V8a3.5 3.5 0 017 0v2.5" fill="none" stroke="currentColor" stroke-width="1.9"/></symbol>
    <symbol id="i-gift" viewBox="0 0 24 24"><rect x="4" y="9" width="16" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M3 9h18M12 9v11M12 9c-2-4-6-4-6-1.5S9.5 9 12 9zm0 0c2-4 6-4 6-1.5S14.5 9 12 9z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></symbol>
    <symbol id="i-repeat" viewBox="0 0 24 24"><path d="M5 11V9.5A3.5 3.5 0 018.5 6H18m0 0l-3-3m3 3l-3 3M19 13v1.5a3.5 3.5 0 01-3.5 3.5H6m0 0l3 3m-3-3l3-3" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0113 0c0 5-6.5 11-6.5 11z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/><circle cx="12" cy="10" r="2.3" fill="none" stroke="currentColor" stroke-width="1.9"/></symbol>
    <symbol id="i-flask" viewBox="0 0 24 24"><path d="M9.5 3.5h5M10 3.5v6L5 18.5A1.5 1.5 0 006.3 20.5h11.4a1.5 1.5 0 001.3-2L14 9.5v-6M7.5 14.5h9" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></symbol>
"""

def sprite():
    s = open(os.path.join(HERE, "_sprite.html")).read()
    return s.replace("</svg>\n", EXTRA_ICONS + "  </svg>\n", 1) if s.rstrip().endswith("</svg>") else s

NAV = [("shop.html", "Shop"), ("index.html#why", "Why DHA"), ("process.html", "How it's made"), ("about.html", "Our story"), ("faq.html", "FAQs")]

def head(title, desc, extra_css=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="theme-color" content="#2C2D42" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&family=Fredoka:wght@500;600;700&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="styles.css" />
  <link rel="stylesheet" href="home.css?v=pack3" />
  <link rel="stylesheet" href="site.css?v=1" />{extra_css}
</head>
"""

def announce():
    return """
  <!-- Announcement -->
  <div class="announce" role="region" aria-label="Announcements">
    <div class="announce__track" data-rotator>
      <p class="is-active">Free UK delivery on orders over £30.</p>
      <p>Subscribe &amp; save 15% on every pack. Cancel anytime.</p>
      <p>Join the list for 10% off your first order.</p>
    </div>
  </div>
"""

def header(active=""):
    links = "".join(f'<a href="{h}"{' aria-current="page"' if h == active else ''}>{t}</a>' for h, t in NAV)
    mob = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV + [("journal.html", "Journal"), ("contact.html", "Contact"), ("account.html", "Account")])
    return f"""
  <!-- Header -->
  <header class="header" data-header>
    <div class="container header__inner">
      <button class="icon-btn header__menu" aria-label="Open menu" data-menu-open><svg><use href="#i-menu"/></svg></button>
      <nav class="header__nav" aria-label="Primary">
        {links}
      </nav>
      <a href="index.html" class="header__logo" aria-label="Chovies home"><img src="images/logo-navy.png" alt="Chovies" width="640" height="146" /></a>
      <div class="header__actions">
        <a class="icon-btn header__account" href="account.html" aria-label="Account"><svg><use href="#i-user"/></svg></a>
        <button class="cart-btn" data-cart-open aria-label="Open cart">
          <svg><use href="#i-bag"/></svg><span class="cart-btn__label">Cart</span><span class="cart-btn__count" data-cart-count>0</span>
        </button>
      </div>
    </div>
  </header>

  <!-- Mobile menu -->
  <div class="drawer drawer--left" data-menu aria-hidden="true">
    <div class="drawer__panel">
      <div class="drawer__head"><img src="images/logo-navy.png" alt="Chovies" class="drawer__logo" /><button class="icon-btn" data-menu-close aria-label="Close menu"><svg><use href="#i-x"/></svg></button></div>
      <nav class="drawer__nav">
        {mob}
      </nav>
    </div>
    <div class="drawer__scrim" data-menu-close></div>
  </div>
"""

LEGAL = [("privacy.html", "Privacy policy"), ("terms.html", "Terms of service"), ("shipping.html", "Shipping policy"),
         ("returns.html", "Returns &amp; refunds"), ("subscription-terms.html", "Subscription terms"),
         ("cookies.html", "Cookie policy"), ("accessibility.html", "Accessibility")]

def footer():
    legal = "".join(f'<a href="{h}">{t}</a>' for h, t in LEGAL)
    return f"""
  <!-- ============ FOOTER ============ -->
  <footer class="footer">
    <svg class="footer__wave" viewBox="0 0 1400 80" preserveAspectRatio="none" aria-hidden="true"><path d="M0 80V40c40-30 100-30 140 0s100 30 140 0 100-30 140 0 100 30 140 0 100-30 140 0 100 30 140 0 100-30 140 0 100 30 140 0 100-30 140 0 100 30 140 0V80z" fill="currentColor"/></svg>
    <div class="footer__inner">
      <div class="container footer__grid footer__grid--4">
        <div class="footer__brand">
          <img src="images/logo-white.png" alt="Chovies" class="footer__logo" />
          <p>Psst… get routine tips, the three-question checklist and 10% off your first order.</p>
          <form class="newsletter" data-newsletter>
            <input type="email" placeholder="Your email" aria-label="Email address" required />
            <button class="btn btn--yellow" type="submit">Join</button>
          </form>
        </div>
        <div class="footer__col"><h4>Shop</h4><a href="shop.html">Shop all</a><a href="product.html">Chovies DHA</a><a href="collection.html">Subscribe &amp; save</a><a href="shop.html#gift">Gift cards</a></div>
        <div class="footer__col"><h4>Learn</h4><a href="about.html">Our story</a><a href="process.html">How it's made</a><a href="ingredients.html">What's inside</a><a href="journal.html">Journal</a></div>
        <div class="footer__col"><h4>Help</h4><a href="faq.html">FAQs</a><a href="contact.html">Contact us</a><a href="shipping.html">Delivery</a><a href="returns.html">Returns</a><a href="account.html">My account</a></div>
      </div>
      <div class="container footer__legal">
        <nav class="footer__policies" aria-label="Policies">{legal}</nav>
        <p>† Subject to final certification and the certificate of analysis. Food supplements should not replace a varied, balanced diet and healthy lifestyle. Do not exceed one Chovies a day. Supervise children while they chew. Speak to your GP or pharmacist if you have questions.</p>
        <div class="footer__base"><p>© 2026 Chovies. All rights reserved.</p><ul class="pay-chips" aria-label="Payment methods"><li>Visa</li><li>Mastercard</li><li>Amex</li><li>PayPal</li><li>Apple Pay</li><li>Google Pay</li></ul></div>
      </div>
    </div>
  </footer>
"""

def cart_drawer():
    return """
  <div class="drawer drawer--right" data-cart aria-hidden="true">
    <div class="drawer__panel">
      <div class="drawer__head"><h3>Your cart</h3><button class="icon-btn" data-cart-close aria-label="Close cart"><svg><use href="#i-x"/></svg></button></div>
      <div class="ship-meter"><p data-ship-text>Free UK delivery on orders over £30</p><div class="ship-meter__bar"><i data-ship-bar></i></div></div>
      <div class="cart-items" data-cart-items></div>
      <div class="drawer__foot">
        <div class="cart-total"><span>Subtotal</span><b data-cart-total>£0.00</b></div>
        <a href="cart.html" class="btn btn--primary btn--block">Checkout <svg><use href="#i-lock"/></svg></a>
        <a href="cart.html" class="drawer__viewcart">View full cart</a>
        <p class="small muted center">Delivery and discounts calculated at checkout</p>
      </div>
    </div>
    <div class="drawer__scrim" data-cart-close></div>
  </div>
"""

def scripts(extra=""):
    return f"""
  <script src="home.js?v=20261208b" defer></script>
  <script src="cart.js?v=1" defer></script>
  <script src="site.js?v=1" defer></script>{extra}
</body>
</html>
"""

def page(title, desc, body, active="", body_class=""):
    return (head(title, desc) + f'<body class="{body_class}">\n' + sprite() + announce() + header(active)
            + "\n  <main>\n" + body + "\n  </main>\n" + footer() + cart_drawer() + scripts())

def crumbs(*parts):
    items = '<a href="index.html">Home</a>' + "".join(
        f'<span aria-hidden="true">/</span>' + (f'<a href="{h}">{t}</a>' if h else f'<span aria-current="page">{t}</span>') for h, t in parts)
    return f'<nav class="crumbs" aria-label="Breadcrumb">{items}</nav>'

CLOUDS = '<svg class="p-hero__clouds" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path d="M0 90V58c60-34 140-38 200-8 40-36 120-40 170-6 46-32 124-32 170 2 44-30 118-30 160 4 50-36 130-38 180-4 44-28 110-28 154 4 52-34 132-36 182 0 44-26 102-28 144 6 40-30 60-30 80-26V90z" fill="currentColor"/></svg>'

def hero(eyebrow, title, lede, tone="sky", crumb=None, img=None, img_alt="", extra=""):
    media = f'<figure class="p-hero__media reveal"><img src="{img}" alt="{img_alt}" /></figure>' if img else ""
    return f"""
    <section class="p-hero p-hero--{tone}{' p-hero--split' if img else ''}">
      <div class="container p-hero__inner">
        <div class="p-hero__copy">
          {crumb or ''}
          <span class="eyebrow">{eyebrow}</span>
          <h1>{title}</h1>
          <p class="p-hero__lede">{lede}</p>
          {extra}
        </div>
        {media}
      </div>
      {CLOUDS}
    </section>
"""

def cta(title="DHA without <span>the fish.</span>", text="One soft, tropical Chovies a day, made gently and sealed one by one."):
    return f"""
    <section class="h-cta">
      <div class="container">
        <div class="h-cta__card reveal">
          <span class="h-cta__puff h-cta__puff--a" aria-hidden="true"></span>
          <span class="h-cta__puff h-cta__puff--b" aria-hidden="true"></span>
          <div class="h-cta__copy">
            <span class="eyebrow eyebrow--sky">Ready when you are</span>
            <h2>{title}</h2>
            <p>{text}</p>
            <div class="h-cta__btns">
              <a href="shop.html" class="btn btn--primary">Shop Chovies <svg><use href="#i-arrow"/></svg></a>
              <a href="product.html" class="btn btn--ghost h-cta__ghost">Try 7 days for £7.99</a>
            </div>
            <ul class="h-cta__chips"><li>Ages 4–12</li><li>No fishy taste</li><li>Skip or cancel anytime</li></ul>
          </div>
          <figure class="h-cta__art">
            <img src="{I['cloud']}" alt="The Chovies pouch floating on a cloud" loading="lazy" />
            <span class="h-cta__sticker" aria-hidden="true"><b>1</b>a day</span>
          </figure>
          <svg class="h-cta__clouds" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60V40c30-22 70-26 100-8 24-26 74-30 104-6 30-24 80-24 108 2 28-22 74-22 100 4 30-26 82-28 112-2 28-20 70-20 98 4 32-24 84-26 112 0 28-18 66-20 92 4 30-22 76-22 104 2 28-20 70-20 98 4 30-22 66-20 92-2V60z" fill="#fff" opacity=".55"/></svg>
        </div>
      </div>
    </section>
"""

def stars(n=5):
    return '<span class="stars stars--sm">' + '<svg><use href="#i-star"/></svg>' * n + '</span>'

CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
