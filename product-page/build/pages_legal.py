from layout import *

CO = "[Company legal name] Ltd"
CO_NO = "[company number]"
ADDR = "[registered office address]"
EMAIL = "hello@chovies.co.uk"
UPDATED = "8 December 2026"

def legal_page(fn, title, intro, sections, tone="sky"):
    toc = "".join(f'<a href="#s{k+1}">{h}</a>' for k, (h, _) in enumerate(sections))
    body_html = "".join(f'<section id="s{k+1}"><h2><span>{k+1:02d}</span>{h}</h2>{b}</section>' for k, (h, b) in enumerate(sections))
    side = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == fn else ""}>{t}</a>' for h, t in LEGAL)
    body = f"""
    <section class="lhead lhead--{tone}">
      <div class="container">
        {crumbs((None, "Policies"), (None, title))}
        <h1>{title}</h1>
        <p>{intro}</p>
        <span class="lhead__date">Last updated {UPDATED}</span>
      </div>
    </section>
    <section class="legal">
      <div class="container legal__grid">
        <aside class="legal__side">
          <nav class="legal__docs" aria-label="All policies"><b>Policies</b>{side}</nav>
          <nav class="legal__toc" aria-label="On this page" data-spy><b>On this page</b>{toc}</nav>
        </aside>
        <div class="prose prose--legal">{body_html}
          <div class="legal__help"><b>Questions about this policy?</b><span>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or use our <a href="contact.html">contact form</a>.</span></div>
        </div>
      </div>
    </section>
"""
    return page(f"{title} · Chovies", f"Chovies {title.lower()}.", body)

def P(*ps): return "".join(f"<p>{p}</p>" for p in ps)
def UL(*li): return "<ul>" + "".join(f"<li>{x}</li>" for x in li) + "</ul>"

def privacy():
    return legal_page("privacy.html", "Privacy policy", "How we collect, use and protect your personal data when you visit our website or buy from us.", [
        ("Who we are", P(f"Chovies is a brand of {CO} (company number {CO_NO}), registered in England and Wales at {ADDR}. We are the data controller for the personal data described in this policy.",
                        f"If you have any questions, contact us at <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.")),
        ("The data we collect", P("We only collect what we need to run our shop and look after you:") + UL(
            "<b>Identity and contact data</b>: name, email address, delivery and billing address, phone number.",
            "<b>Order data</b>: products bought, subscription details, order history and communications with us.",
            "<b>Payment data</b>: processed securely by our payment providers. We never see or store your full card details.",
            "<b>Technical data</b>: IP address, device and browser type, and how you use our site, collected through cookies (see our <a href=\"cookies.html\">cookie policy</a>).",
            "<b>Marketing preferences</b>: whether you've chosen to receive emails from us.")
            + P("We do not knowingly collect personal data from children. Accounts and orders must be placed by an adult.")),
        ("How we use your data", P("We use your data to:") + UL(
            "process and deliver your orders and manage your subscription (performance of a contract);",
            "send service emails such as order confirmations, delivery updates and renewal reminders (performance of a contract);",
            "answer your questions and handle returns (legitimate interests);",
            "improve our website, products and service (legitimate interests);",
            "send marketing emails, only if you've opted in (consent). You can unsubscribe at any time;",
            "meet our legal, tax and accounting obligations (legal obligation).")),
        ("Who we share it with", P("We share data only with trusted service providers who help us run our business, under contracts that protect your data:") + UL(
            "our e-commerce platform provider (Shopify);", "payment providers;", "delivery and fulfilment partners;", "email and customer service tools;", "analytics providers, where you've consented.")
            + P("We never sell your personal data. Some providers may process data outside the UK; where they do, we make sure appropriate safeguards are in place, such as the UK International Data Transfer Agreement.")),
        ("How long we keep it", P("We keep order and account data for as long as your account is active and then for up to 6 years to meet tax and legal requirements. Marketing data is kept until you unsubscribe.")),
        ("Your rights", P("Under UK data protection law you have the right to:") + UL(
            "access the personal data we hold about you;", "ask us to correct or delete it;", "object to or restrict how we use it;", "ask for a copy in a portable format;", "withdraw consent at any time, where we rely on consent.")
            + P(f"To use any of these rights, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. If you're unhappy with how we've handled your data, you can complain to the Information Commissioner's Office at <a href=\"https://ico.org.uk\" rel=\"noopener\">ico.org.uk</a>.")),
        ("Security", P("We use industry-standard security, including encrypted connections (HTTPS) and secure, PCI-compliant payment processing. Access to personal data is limited to people who need it.")),
        ("Changes to this policy", P("We may update this policy from time to time. The latest version will always be on this page, with the date it was last updated.")),
    ])

def terms():
    return legal_page("terms.html", "Terms of service", "The terms that apply when you use our website and buy Chovies from us.", [
        ("About us", P(f"This website is operated by {CO} (company number {CO_NO}), registered in England and Wales at {ADDR} (\"Chovies\", \"we\", \"us\"). By using our site or placing an order you agree to these terms.")),
        ("Our products", P("Chovies are food supplements for children aged 4 to 12. Food supplements should not replace a varied, balanced diet and healthy lifestyle. Do not exceed one Chovies a day. Supervise children while they chew. If you have any questions about your child's health or diet, speak to your GP or pharmacist before use.",
                         "We make every effort to show our products accurately, but packaging may vary slightly from images on the site.")),
        ("Ordering", P("Orders must be placed by someone aged 18 or over. When you place an order you'll receive an email confirming we've received it. A contract is formed when we email you to confirm dispatch.",
                      "We may refuse or cancel an order, for example if a product is out of stock or there's an error in the price. If we do, we'll refund you in full.")),
        ("Prices and payment", P("All prices are in pounds sterling (GBP) and include VAT where applicable. Delivery charges are shown at checkout before you pay. We accept the payment methods shown at checkout. Payment is taken when you place your order.")),
        ("Subscriptions", P("If you choose subscribe &amp; save, our <a href=\"subscription-terms.html\">subscription terms</a> also apply.")),
        ("Delivery", P("Delivery is covered in our <a href=\"shipping.html\">shipping policy</a>. Risk in the products passes to you on delivery.")),
        ("Your right to cancel", P("Under the Consumer Contracts Regulations you can cancel your order within 14 days of receiving it. For hygiene and safety reasons, this right does not apply to sealed food supplements once the seal is broken. Full details are in our <a href=\"returns.html\">returns &amp; refunds policy</a>.",
                                 "Nothing in these terms affects your statutory rights under the Consumer Rights Act 2015.")),
        ("Our liability", P("If we fail to comply with these terms, we are responsible for loss or damage you suffer that is a foreseeable result of our breach. We do not exclude or limit liability where it would be unlawful to do so, including for death or personal injury caused by our negligence, or for fraud.")),
        ("Website use", P("You may use our site for personal, non-commercial purposes. All content, including text, images, the Chovies name and characters, belongs to us or our licensors and may not be copied without permission.")),
        ("Governing law", P("These terms are governed by the law of England and Wales. You can bring proceedings in the courts of England and Wales, or, if you live in Scotland or Northern Ireland, in the courts of your home nation.")),
    ])

def shipping():
    table = """<div class="ltable"><div class="ltable__row ltable__row--head"><span>Service</span><span>Delivery time</span><span>Cost</span></div>
      <div class="ltable__row"><span>UK standard tracked</span><span>2–3 working days</span><span>£3.49, free over £30</span></div>
      <div class="ltable__row"><span>UK express tracked</span><span>Next working day if ordered by 1pm</span><span>£5.99</span></div>
      <div class="ltable__row"><span>Subscriptions</span><span>2–3 working days</span><span>Free over £30</span></div></div>"""
    return legal_page("shipping.html", "Shipping policy", "Where we deliver, how long it takes and what it costs.", [
        ("Where we deliver", P("We currently deliver to addresses in the United Kingdom, including Northern Ireland, the Scottish Highlands and islands. Some remote areas may take an extra 1–2 days.")),
        ("Delivery options and costs", table + P("Delivery charges are shown at checkout before you pay.")),
        ("Dispatch", P("Orders placed before 1pm on a working day are usually dispatched the same day. Orders placed after 1pm, at weekends or on bank holidays are dispatched the next working day.")),
        ("Tracking", P("You'll receive a tracking link by email as soon as your order has been dispatched. You can also see your order status in your <a href=\"account.html\">account</a>.")),
        ("Letterbox delivery", P("Our packs are designed to fit through most letterboxes, so you don't need to be in.")),
        ("Problems with delivery", P(f"If your order hasn't arrived within 5 working days of dispatch, or arrives damaged, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> with your order number and we'll sort it out.")),
    ], tone="mint")

def returns():
    return legal_page("returns.html", "Returns &amp; refunds", "Our happy guarantee, your right to cancel, and how refunds work.", [
        ("Our 30-day happy guarantee", P(f"If your child doesn't get on with Chovies, tell us within 30 days of receiving your first order and we'll make it right, with a refund for that first pack. Just email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> with your order number. The guarantee applies once per household, to the first order only.")),
        ("Your right to cancel", P("You can cancel an order within 14 days of receiving it and return any unopened products for a full refund. Please return items in their original condition with the seal intact.",
                                  "For hygiene and safety reasons we cannot accept returns of opened food supplements, except under our happy guarantee or if the product is faulty.")),
        ("Faulty or incorrect items", P("If something arrives damaged, faulty or isn't what you ordered, contact us within 30 days. We'll replace it or refund you in full, including any delivery costs. You won't need to send it back unless we ask.")),
        ("How to return", UL("Email us with your order number and the items you'd like to return.", "We'll reply with the return address and instructions.", "Send the items back using a tracked service. You're responsible for return postage unless the item is faulty or incorrect.")),
        ("Refunds", P("We'll process your refund within 14 days of receiving your return, or of agreeing a refund under our guarantee. Refunds go back to your original payment method. Your bank may take a few extra days to show it.")),
        ("Subscriptions", P("You can cancel your subscription at any time from your account. If a renewal has already been dispatched, the normal returns rules above apply to that order. See our <a href=\"subscription-terms.html\">subscription terms</a>.")),
    ], tone="peach")

def subs():
    return legal_page("subscription-terms.html", "Subscription terms", "How subscribe &amp; save works, and how to change or cancel it.", [
        ("How it works", P("When you choose subscribe &amp; save, you agree to receive a new pack every 30 days, billed automatically to your saved payment method, until you cancel. Subscriptions save 15% on the one-time price.")),
        ("Billing", P("Your first payment is taken when you place your order. Each renewal is charged on your billing date, every 30 days. We'll email you a reminder 3 days before each charge.")),
        ("Skip, pause or change", P("From your <a href=\"account.html\">account</a> you can skip a delivery, pause for up to 3 months, change your pack, move your billing date or update your address and payment details at any time before your next billing date.")),
        ("Cancelling", P(f"There's no minimum term. You can cancel at any time from your account, or by emailing <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. Cancellations made before your next billing date take effect immediately and you won't be charged again.")),
        ("Price changes", P("If our prices change, we'll email you at least 30 days before the new price applies to your subscription, so you can cancel or change it if you want to.")),
        ("Failed payments", P("If a payment fails, we'll let you know and try again over the following days. If we still can't take payment, your subscription will be paused until you update your details.")),
        ("Your right to cancel", P("Your statutory 14-day right to cancel applies to your first order. See our <a href=\"returns.html\">returns &amp; refunds policy</a>.")),
    ], tone="lilac")

def cookies():
    table = """<div class="ltable"><div class="ltable__row ltable__row--head"><span>Type</span><span>What it does</span><span>Can I turn it off?</span></div>
      <div class="ltable__row"><span>Strictly necessary</span><span>Keeps your cart, checkout and account working securely.</span><span>No</span></div>
      <div class="ltable__row"><span>Preferences</span><span>Remembers choices like your cookie settings.</span><span>Yes</span></div>
      <div class="ltable__row"><span>Analytics</span><span>Helps us understand how the site is used so we can improve it.</span><span>Yes</span></div>
      <div class="ltable__row"><span>Marketing</span><span>Measures our ads and shows relevant offers on other sites.</span><span>Yes</span></div></div>"""
    return legal_page("cookies.html", "Cookie policy", "What cookies we use and how you can control them.", [
        ("What cookies are", P("Cookies are small text files stored on your device when you visit a website. They help the site work and tell us how it's being used.")),
        ("The cookies we use", table),
        ("Your choices", P("When you first visit our site, we'll ask for your consent to non-essential cookies. You can change your mind at any time using the cookie settings link in the footer, or through your browser settings. Blocking strictly necessary cookies may stop parts of the site, like the cart, from working.")),
        ("Third-party cookies", P("Some cookies are set by our service providers, such as Shopify, our payment providers and analytics tools. Their use of data is covered by their own privacy policies.")),
        ("More information", P("See our <a href=\"privacy.html\">privacy policy</a> for how we handle personal data.")),
    ])

def accessibility():
    return legal_page("accessibility.html", "Accessibility", "We want every parent to be able to use our website easily.", [
        ("Our commitment", P("We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA. We design with clear contrast, readable type, keyboard navigation and descriptive text for images.")),
        ("What we've done", UL("Every page can be navigated with a keyboard, with visible focus states.", "Images have text alternatives.", "Motion is reduced when your device asks for it.", "Text can be zoomed up to 200% without losing content.")),
        ("Known limitations", P("Some third-party content, such as embedded videos or payment pages, may not fully meet our standards. We're working with providers to improve this.")),
        ("Feedback", P(f"If you find something hard to use, please tell us at <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. We'll aim to reply within 2 working days and can take orders by email if the site isn't working for you.")),
    ], tone="butter")

PAGES = {"privacy.html": privacy, "terms.html": terms, "shipping.html": shipping, "returns.html": returns,
         "subscription-terms.html": subs, "cookies.html": cookies, "accessibility.html": accessibility}
