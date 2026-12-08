from layout import *

PRODUCTS = [
    # id, cat, tag, name, blurb, price, per-day, img, alt, ribbon, tint, subscribable
    ("trial", "packs", "Try it", "7-day trial", "A low-risk first week for curious kids.", 7.99, "£1.14 a day", I["spoon"], "One Chovies on a ceramic spoon", "", "mint", False),
    ("p30", "packs sub", "The everyday", "1 pack · 28 Chovies", "One Chovies a day for four weeks of school mornings.", 24.99, "89p a day", I["sky"], "The Chovies pouch against a blue sky", "Most loved", "sky", True),
    ("p60", "packs sub", "For families", "2 packs · 56 Chovies", "Our best value, for loyal fans and siblings.", 44.99, "80p a day", I["pedestal"], "The Chovies pouch with a bowl of Chovies", "Best value", "peach", True),
    ("gift", "gift", "Gift card", "Chovies gift card", "Sent by email, ready for the parents in your life.", 25.00, "From £10", I["cloud"], "The Chovies pouch on a cloud", "", "lilac", False),
]

def card(p, default_sub=False):
    pid, cat, tag, name, blurb, price, per, img, alt, ribbon, tint, sub = p
    on_sub = default_sub and sub
    shown = price * (0.85 if on_sub else 1)
    toggle = f"""<div class="plan-toggle" role="group" aria-label="Purchase type">
            <button type="button" data-card-plan="once" class="{'' if on_sub else 'is-on'}" aria-pressed="{str(not on_sub).lower()}">One-time</button>
            <button type="button" data-card-plan="sub" class="{'is-on' if on_sub else ''}" aria-pressed="{str(on_sub).lower()}">Subscribe <em>−15%</em></button>
          </div>""" if sub else f'<div class="plan-toggle plan-toggle--static"><span>{"One-off, no subscription" if pid == "trial" else "£10, £25 or £50"}</span></div>'
    rib = f'<span class="shop-card__ribbon">{ribbon}</span>' if ribbon else ""
    anchor = ' id="gift"' if pid == "gift" else ""
    return f"""
      <article class="shop-card shop-card--{tint} reveal" data-card="{pid}" data-cat="{cat}" data-price="{price}"{anchor}>
        <a href="product.html" class="shop-card__media">{rib}<img src="{img}" alt="{alt}" loading="lazy" /></a>
        <div class="shop-card__body">
          <span class="shop-card__tag">{tag}</span>
          <h3><a href="product.html">{name}</a></h3>
          <p>{blurb}</p>
          {toggle}
          <div class="shop-card__foot">
            <div class="shop-card__price"><b data-card-price>£{shown:.2f}</b><span>{per}</span></div>
            <button class="shop-card__add" data-add="{pid}" aria-label="Add {name} to cart"><span>Add</span><svg><use href="#i-bag"/></svg></button>
          </div>
        </div>
      </article>"""

def shop():
    cards = "".join(card(p) for p in PRODUCTS)
    body = hero("Shop", "Every pack, one gentle Chovies a day.",
                "Fish-free algal DHA for ages 4–12, sealed one by one. Start with a week, or subscribe and save 15% on every delivery.",
                tone="sky", crumb=crumbs((None, "Shop all")),
                extra='<ul class="p-hero__chips"><li><svg><use href="#i-truck"/></svg>Free UK delivery over £30</li><li><svg><use href="#i-repeat"/></svg>Skip or cancel anytime</li><li><svg><use href="#i-shield"/></svg>30-day happy guarantee</li></ul>')
    body += f"""
    <section class="section shop-sec">
      <div class="container">
        <div class="shop-bar">
          <div class="chips" role="tablist" aria-label="Filter products" data-filter>
            <button class="chip is-on" data-f="all">All <span>4</span></button>
            <button class="chip" data-f="packs">Packs <span>3</span></button>
            <button class="chip" data-f="sub">Subscribe &amp; save <span>2</span></button>
            <button class="chip" data-f="gift">Gifts <span>1</span></button>
          </div>
          <label class="sort"><span>Sort</span><select data-sort><option value="featured">Featured</option><option value="low">Price, low to high</option><option value="high">Price, high to low</option></select><svg><use href="#i-chev"/></svg></label>
        </div>
        <div class="shop-grid" data-grid>{cards}
        </div>
      </div>
    </section>

    <section class="section pick">
      <div class="container">
        <div class="section-head reveal"><span class="eyebrow eyebrow--tang">Not sure?</span><h2>Which pack is right for you?</h2><p>Every pack has 28 Chovies inside, one for each morning. Choose one pack or two.</p></div>
        <div class="pick-table reveal" role="table" aria-label="Pack comparison">
          <div class="pick-row pick-row--head" role="row"><span role="columnheader"></span><span role="columnheader">7-day trial</span><span role="columnheader" class="is-hl">1 pack</span><span role="columnheader">2 packs</span></div>
          <div class="pick-row" role="row"><span role="rowheader">Chovies</span><span>7</span><span class="is-hl">28</span><span>56</span></div>
          <div class="pick-row" role="row"><span role="rowheader">One-time price</span><span>£7.99</span><span class="is-hl">£24.99</span><span>£44.99</span></div>
          <div class="pick-row" role="row"><span role="rowheader">Subscribe &amp; save</span><span class="muted">Not available</span><span class="is-hl"><b>£21.24</b></span><span><b>£38.24</b></span></div>
          <div class="pick-row" role="row"><span role="rowheader">Cost per day</span><span>£1.14</span><span class="is-hl">89p</span><span>80p</span></div>
          <div class="pick-row" role="row"><span role="rowheader">Best for</span><span>Trying the taste</span><span class="is-hl">One child, every day</span><span>Siblings or stocking up</span></div>
          <div class="pick-row pick-row--cta" role="row"><span></span><span><button class="btn btn--ghost btn--sm" data-add="trial"><span>Add trial</span></button></span><span class="is-hl"><button class="btn btn--navy btn--sm" data-add="p30" data-plan="sub"><span>Subscribe</span></button></span><span><button class="btn btn--ghost btn--sm" data-add="p60" data-plan="sub"><span>Subscribe</span></button></span></div>
        </div>
      </div>
    </section>

    <section class="section perks">
      <div class="container perks__grid">
        <div class="perk reveal"><span class="perk__icon perk__icon--sky"><svg><use href="#i-repeat"/></svg></span><h3>Subscribe &amp; save 15%</h3><p>A fresh pack every 28 days. Skip, pause or cancel from your account in two taps.</p></div>
        <div class="perk reveal"><span class="perk__icon perk__icon--mint"><svg><use href="#i-truck"/></svg></span><h3>Free UK delivery over £30</h3><p>Tracked delivery, usually within 2–3 working days. Letterbox friendly.</p></div>
        <div class="perk reveal"><span class="perk__icon perk__icon--peach"><svg><use href="#i-heart"/></svg></span><h3>30-day happy guarantee</h3><p>If your child isn't keen on their first pack, tell us and we'll make it right.</p></div>
      </div>
    </section>
""" + cta()
    return page("Shop all · Chovies", "Shop Chovies: fish-free 250 mg algal DHA for kids aged 4–12. 7-day trial and 28-Chovies packs, subscribe and save 15%.", body, active="shop.html")

def collection():
    cards = "".join(card(p, default_sub=True) for p in PRODUCTS if p[11])
    body = hero("Collection", "Subscribe &amp; save.", "A fresh pack every 28 days, 15% off every delivery, and free to skip, pause or cancel whenever you like.",
                tone="peach", crumb=crumbs(("shop.html", "Shop"), (None, "Subscribe &amp; save")), img=I["breakfast"], img_alt="Breakfast table with the Chovies pouch",
                extra='<div class="p-hero__ctas"><a href="#packs" class="btn btn--primary">See the packs <svg><use href="#i-arrow"/></svg></a><a href="subscription-terms.html" class="btn btn--ghost">How it works</a></div>')
    body += f"""
    <section class="section steps3">
      <div class="container">
        <div class="section-head reveal"><span class="eyebrow eyebrow--sky">How it works</span><h2>Set it once. Forget the reorder.</h2></div>
        <ol class="steps3__list">
          <li class="reveal"><span class="steps3__n">1</span><h3>Pick one pack or two</h3><p>Each pack holds 28 Chovies. Both options are 15% off when you subscribe.</p></li>
          <li class="reveal"><span class="steps3__n">2</span><h3>We deliver every 28 days</h3><p>Your next pack lands before the last one runs out. We email you 3 days ahead.</p></li>
          <li class="reveal"><span class="steps3__n">3</span><h3>You stay in control</h3><p>Skip a month, change pack, move a date or cancel anytime from your account.</p></li>
        </ol>
      </div>
    </section>

    <section class="section shop-sec shop-sec--tint" id="packs">
      <div class="container">
        <div class="section-head section-head--row reveal"><div><span class="eyebrow eyebrow--tang">2 products</span><h2>Subscription packs</h2></div><p class="h-shop__note">Prices shown with subscribe &amp; save. Switch to one-time on any card.</p></div>
        <div class="shop-grid shop-grid--2">{cards}
          <aside class="shop-promo reveal">
            <span class="eyebrow">Just curious?</span>
            <h3>Try a week first.</h3>
            <p>Seven Chovies, one-off, no subscription. If they love the taste, subscribe later.</p>
            <button class="btn btn--yellow" data-add="trial"><span>Add 7-day trial · £7.99</span></button>
            <img src="{I['spoon']}" alt="" loading="lazy" />
          </aside>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container faq__grid">
        <div class="faq__head reveal"><span class="eyebrow eyebrow--tang">Subscription questions</span><h2>No small print surprises.</h2><p>Read the full <a class="link-u" href="subscription-terms.html">subscription terms</a>.</p></div>
        <div class="accordion accordion--lg" data-accordion>
          <details><summary>Can I cancel anytime?<svg><use href="#i-plus"/></svg></summary><div class="accordion__body"><p>Yes. There's no minimum term. Cancel from your account before your next billing date and you won't be charged again.</p></div></details>
          <details><summary>When will I be charged?<svg><use href="#i-plus"/></svg></summary><div class="accordion__body"><p>On the day you order, then every 28 days. We email a reminder 3 days before each charge.</p></div></details>
          <details><summary>Can I skip a delivery?<svg><use href="#i-plus"/></svg></summary><div class="accordion__body"><p>Yes. Skip one delivery or pause for up to 3 months from your account.</p></div></details>
          <details><summary>Can I switch between one and two packs?<svg><use href="#i-plus"/></svg></summary><div class="accordion__body"><p>Anytime. The change applies from your next delivery.</p></div></details>
        </div>
      </div>
    </section>
""" + cta()
    return page("Subscribe & save · Chovies", "Subscribe to Chovies and save 15% on every pack of 28 Chovies. Skip, pause or cancel anytime.", body, active="shop.html")

def cart():
    upsell = "".join(card(p) for p in PRODUCTS if p[0] in ("trial", "gift"))
    body = f"""
    <section class="cartpage" data-cart-page>
      <div class="container">
        <div class="cartpage__head">{crumbs((None, "Cart"))}<h1>Your cart <span data-cart-count-label>0 items</span></h1></div>
        <div class="cartpage__grid">
          <div class="cartpage__main">
            <div class="ship-meter ship-meter--page"><p data-ship-text>Free UK delivery on orders over £30</p><div class="ship-meter__bar"><i data-ship-bar></i></div></div>
            <div class="cartpage__lines" data-cart-lines></div>
            <div class="cartpage__extras">
              <label class="field"><span>Order note (optional)</span><textarea rows="3" placeholder="Delivery instructions, gift message…"></textarea></label>
              <label class="check"><input type="checkbox" /><span>This is a gift. Hide prices on the packing slip.</span></label>
            </div>
          </div>
          <aside class="summary">
            <h2>Order summary</h2>
            <dl>
              <div><dt>Subtotal</dt><dd data-sum-sub>£0.00</dd></div>
              <div data-sum-save-row hidden><dt>Subscribe &amp; save</dt><dd class="is-save" data-sum-save>£0.00</dd></div>
              <div><dt>UK delivery</dt><dd data-sum-ship>—</dd></div>
              <div class="summary__total"><dt>Total</dt><dd data-sum-total>£0.00</dd></div>
            </dl>
            <form class="promo" onsubmit="event.preventDefault()"><input type="text" placeholder="Discount code" aria-label="Discount code" /><button class="btn btn--ghost btn--sm" type="submit">Apply</button></form>
            <a href="#" class="btn btn--primary btn--block summary__checkout">Secure checkout <svg><use href="#i-lock"/></svg></a>
            <div class="express"><span>Express checkout</span><div><button type="button">Apple Pay</button><button type="button">Google Pay</button><button type="button">PayPal</button></div></div>
            <ul class="summary__trust"><li><svg><use href="#i-shield"/></svg>30-day happy guarantee</li><li><svg><use href="#i-repeat"/></svg>Subscriptions: skip or cancel anytime</li><li><svg><use href="#i-truck"/></svg>Dispatched within 1 working day</li></ul>
          </aside>
        </div>
      </div>
    </section>
    <section class="section shop-sec shop-sec--tint upsell">
      <div class="container">
        <div class="section-head section-head--row reveal"><div><span class="eyebrow eyebrow--sky">Little extras</span><h2>You might also like</h2></div></div>
        <div class="shop-grid shop-grid--2">{upsell}</div>
      </div>
    </section>
"""
    return page("Your cart · Chovies", "Your Chovies cart.", body)

def account():
    body = f"""
    <section class="acct">
      <div class="container">
        <div class="acct__head">{crumbs((None, "Account"))}<h1>Welcome back.</h1><p>Sign in to manage your subscription, track orders and update your details.</p></div>
        <div class="acct__grid">
          <form class="acct-card" onsubmit="event.preventDefault()">
            <h2>Sign in</h2>
            <label class="field"><span>Email</span><input type="email" autocomplete="email" required /></label>
            <label class="field"><span>Password</span><input type="password" autocomplete="current-password" required /></label>
            <a href="#" class="link-u small">Forgot your password?</a>
            <button class="btn btn--navy btn--block" type="submit">Sign in</button>
          </form>
          <form class="acct-card acct-card--tint" onsubmit="event.preventDefault()">
            <h2>New here?</h2>
            <p class="muted">Create an account to manage subscriptions and check out faster.</p>
            <div class="field-row"><label class="field"><span>First name</span><input type="text" autocomplete="given-name" /></label><label class="field"><span>Last name</span><input type="text" autocomplete="family-name" /></label></div>
            <label class="field"><span>Email</span><input type="email" autocomplete="email" required /></label>
            <label class="field"><span>Password</span><input type="password" autocomplete="new-password" required /></label>
            <label class="check"><input type="checkbox" /><span>Email me routine tips and offers. Unsubscribe anytime.</span></label>
            <button class="btn btn--primary btn--block" type="submit">Create account</button>
            <p class="small muted">By creating an account you agree to our <a class="link-u" href="terms.html">terms</a> and <a class="link-u" href="privacy.html">privacy policy</a>.</p>
          </form>
        </div>
        <ul class="acct__perks">
          <li><svg><use href="#i-repeat"/></svg><b>Manage subscriptions</b><span>Skip, pause, swap or cancel</span></li>
          <li><svg><use href="#i-truck"/></svg><b>Track orders</b><span>Live delivery updates</span></li>
          <li><svg><use href="#i-pin"/></svg><b>Saved addresses</b><span>Faster checkout</span></li>
        </ul>
      </div>
    </section>
"""
    return page("Account · Chovies", "Sign in or create a Chovies account.", body)

def notfound():
    body = f"""
    <section class="nf">
      <div class="container nf__inner">
        <img src="{I['buddy']}" alt="" class="nf__img" />
        <span class="eyebrow eyebrow--sky">Error 404</span>
        <h1>This page floated off.</h1>
        <p>We couldn't find what you were looking for. Let's get you back to somewhere sunny.</p>
        <div class="p-hero__ctas"><a href="index.html" class="btn btn--navy">Back to home</a><a href="shop.html" class="btn btn--ghost">Shop Chovies</a></div>
      </div>
    </section>
"""
    return page("Page not found · Chovies", "Page not found.", body)

PAGES = {"shop.html": shop, "collection.html": collection, "cart.html": cart, "account.html": account, "404.html": notfound}
