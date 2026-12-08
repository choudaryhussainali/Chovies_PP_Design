from layout import *

def about():
    body = hero("Our story", "Made for the kids who push the fish away.",
                "Chovies exists for parents who want DHA in the routine without the battle at dinner. One soft, tropical Chovies a day, made gently and sealed one by one.",
                tone="butter", crumb=crumbs((None, "Our story")), img=I["family"], img_alt="A parent and child at breakfast holding the Chovies pouch")
    body += f"""
    <section class="section story">
      <div class="container story__grid">
        <div class="story__copy reveal">
          <span class="eyebrow eyebrow--tang">Why Chovies</span>
          <h2>Fish is the classic DHA source. Most kids aren't having it.</h2>
          <p>Oily fish is the best-known source of DHA, and plenty of children simply won't eat it. Fish oil capsules are hard to swallow and harder to sell to a seven-year-old.</p>
          <p>So we went to where fish get their DHA in the first place: algae. Then we wrapped it in a soft, tropical bite that kids actually ask for, and sealed each one on its own so the last one in the pack is as fresh as the first.</p>
          <a href="process.html" class="link-arrow">See how it's made <svg><use href="#i-arrow"/></svg></a>
        </div>
        <figure class="story__img reveal"><img src="{I['plate']}" alt="A child's plate with fish fingers left untouched" loading="lazy" /><figcaption>Sound familiar?</figcaption></figure>
      </div>
    </section>

    <section class="facts-band">
      <div class="container facts-band__grid">
        <div class="stat-card stat-card--butter reveal"><img src="https://d8j0ntlcm91z4.cloudfront.net/user_37yCYGC6O0lUVz3MKHk444xou91/hf_20261208_112319_ac299c85-1f8e-4410-b6e4-ec4e05ae4145.png" alt="" loading="lazy" /><b>250<small>mg</small></b><span>algal DHA in every Chovies<sup>†</sup></span></div>
        <div class="stat-card stat-card--sky reveal"><img src="https://d8j0ntlcm91z4.cloudfront.net/user_37yCYGC6O0lUVz3MKHk444xou91/hf_20261208_112321_58751e8e-5ec6-42e6-8878-8d2b32db6e58.png" alt="" loading="lazy" /><b>30–45<small>°C</small></b><span>gentle temperature for the DHA filling</span></div>
        <div class="stat-card stat-card--mint reveal"><img src="https://d8j0ntlcm91z4.cloudfront.net/user_37yCYGC6O0lUVz3MKHk444xou91/hf_20261208_112319_7c7ccb6b-c8be-407f-97a4-266236a08458.png" alt="" loading="lazy" /><b>&lt;1<small>%</small></b><span>oxygen in every nitrogen-flushed sachet</span></div>
        <div class="stat-card stat-card--lilac reveal"><img src="https://d8j0ntlcm91z4.cloudfront.net/user_37yCYGC6O0lUVz3MKHk444xou91/hf_20261208_112321_2757e646-d851-44ce-9d46-0756398f9d9b.png" alt="" loading="lazy" /><b>4–12</b><span>the ages we make Chovies for</span></div>
      </div>
    </section>

    <section class="section values">
      <div class="container">
        <div class="section-head reveal"><span class="eyebrow eyebrow--sky">What we stand for</span><h2>Four promises in every pack.</h2></div>
        <div class="values__grid">
          <article class="value value--sky reveal"><span class="value__icon"><svg><use href="#i-leaf"/></svg></span><h3>Fish-free by design</h3><p>Our DHA comes from algae, not fish. No fishy taste, no fishy burps, nothing to hide in dinner.</p></article>
          <article class="value value--peach reveal"><span class="value__icon"><svg><use href="#i-flask"/></svg></span><h3>Gentle, not cooked</h3><p>The DHA filling is prepared at 30–45°C and kept apart from the hot steps of making the shell.</p></article>
          <article class="value value--mint reveal"><span class="value__icon"><svg><use href="#i-shield"/></svg></span><h3>Honest labels</h3><p>No overhyped claims. We publish how Chovies are made and share our certificate of analysis on request.<sup>†</sup></p></article>
          <article class="value value--lilac reveal"><span class="value__icon"><svg><use href="#i-heart"/></svg></span><h3>Kid-first taste</h3><p>Mango and passion fruit flavour that feels like a treat at breakfast, without being just another sweet.</p></article>
        </div>
      </div>
    </section>

    <section class="section quote-sec">
      <div class="container quote-sec__inner reveal">
        <svg class="quote-sec__mark" viewBox="0 0 48 36" aria-hidden="true"><path d="M0 36V22C0 9 7 2 19 0l2 6c-7 2-10 6-10 12h9v18zm27 0V22C27 9 34 2 46 0l2 6c-7 2-10 6-10 12h9v18z" fill="currentColor"/></svg>
        <blockquote>We wanted the DHA routine to be the easiest two minutes of the morning, not another thing to negotiate.</blockquote>
        <p>The Chovies team</p>
      </div>
    </section>

    <section class="section split-feature">
      <div class="container split-feature__grid">
        <figure class="split-feature__img reveal"><img src="{I['sachets']}" alt="The Chovies pouch with individually sealed sachets" loading="lazy" /></figure>
        <div class="reveal">
          <span class="eyebrow eyebrow--tang">Looking ahead</span>
          <h2>Better habits, one sachet at a time.</h2>
          <p class="lede-sm">We're working on recyclable sachet materials and plastic-free outer packaging. We'll share progress here as it happens, not before.</p>
          <ul class="ticklist"><li>{CHECK}Algae-sourced DHA, not fish</li><li>{CHECK}Vegan, gelatin-free and halal<sup>†</sup></li><li>{CHECK}Letterbox-friendly delivery</li></ul>
        </div>
      </div>
    </section>
""" + cta()
    return page("Our story · Chovies", "Why we made Chovies: fish-free algal DHA for kids who push the fish away.", body, active="about.html")

def process():
    steps = [
        ("01", "Source", "Algal DHA oil", "Our DHA comes from algae grown in controlled tanks. It's the original source fish get their DHA from.", "sky"),
        ("02", "Prepare", "30–45°C filling", "The DHA filling is prepared at a gentle 30–45°C, far below the temperatures used to cook a typical gummy.", "peach"),
        ("03", "Shape", "Shell made separately", "The tropical shell is shaped and cooled on its own line, so the DHA never meets the hot steps.", "mint"),
        ("04", "Fill", "Filled and cooled", "Each shell is filled with the DHA centre, then cooled at 15–40°C to set.", "lilac"),
        ("05", "Seal", "Nitrogen foil, &lt;1% oxygen", "Every Chovies is sealed alone in a nitrogen-flushed foil sachet with oxygen below 1%.", "butter"),
    ]
    st = "".join(f"""
          <li class="pstep pstep--{t} reveal"><span class="pstep__n">{n}</span><div><span class="pstep__k">{k}</span><h3>{h}</h3><p>{p}</p></div></li>""" for n, k, h, p, t in steps)
    body = hero("How it's made", "Made gently, sealed one by one.",
                "DHA is a delicate oil. Heat and oxygen are two things that damage it, so we built our process around keeping both away.",
                tone="mint", crumb=crumbs((None, "How it's made")), img=I["algae"], img_alt="A glass flask of green algae")
    body += f"""
    <section class="section">
      <div class="container pflow">
        <div class="pflow__intro reveal">
          <span class="eyebrow eyebrow--sky">Five steps</span>
          <h2>From algae to sachet.</h2>
          <p>Most gummies are cooked at 70–110°C and dried for days. Chovies keep the DHA filling cool and the shell separate.</p>
          <img src="{I['sachet']}" alt="An opened Chovies sachet" loading="lazy" />
        </div>
        <ol class="pflow__steps">{st}
        </ol>
      </div>
    </section>

    <section class="section temp-sec">
      <div class="container">
        <div class="section-head reveal"><span class="eyebrow eyebrow--tang">Temperature matters</span><h2>Where the DHA is, it stays cool.</h2></div>
        <div class="temp-compare reveal">
          <div class="temp-card temp-card--us"><span class="temp-card__label">Chovies DHA filling</span><b>30–45°C</b><div class="temp-bar"><i style="width:34%"></i></div><p>Prepared gently, kept apart from the shell's hot steps.</p></div>
          <div class="temp-card"><span class="temp-card__label">Typical gummy cook</span><b>70–110°C</b><div class="temp-bar temp-bar--hot"><i style="width:92%"></i></div><p>Ingredients are usually cooked together, then dried for days.</p></div>
        </div>
      </div>
    </section>

    <section class="section split-feature split-feature--rev">
      <div class="container split-feature__grid">
        <div class="reveal">
          <span class="eyebrow eyebrow--sky">Tested, not just trusted</span>
          <h2>Every batch, checked.</h2>
          <p class="lede-sm">Chovies are third-party tested, and every batch comes with a certificate of analysis. Ask us and we'll send you the latest one.<sup>†</sup></p>
          <ul class="ticklist"><li>{CHECK}DHA content per Chovies</li><li>{CHECK}Purity and contaminants</li><li>{CHECK}Oxygen level in the sachet</li></ul>
          <a href="contact.html" class="btn btn--navy">Request a certificate <svg><use href="#i-arrow"/></svg></a>
        </div>
        <figure class="split-feature__img reveal"><img src="{I['sachets']}" alt="The Chovies pouch with sealed sachets" loading="lazy" /></figure>
      </div>
    </section>
""" + cta()
    return page("How it's made · Chovies", "How Chovies are made: algal DHA filling prepared at 30–45°C and every Chovies sealed in nitrogen foil.", body, active="process.html")

def ingredients():
    body = hero("What's inside", "Short list. Nothing fishy.",
                "Here's exactly what goes into every Chovies, and what we leave out.",
                tone="lilac", crumb=crumbs((None, "What's inside")), img=I["taste"], img_alt="Chovies with mango, passion fruit and raspberries")
    body += f"""
    <section class="section">
      <div class="container inside__grid">
        <article class="inside-hero reveal">
          <span class="eyebrow">The star</span>
          <h2>250 mg algal DHA<sup>†</sup></h2>
          <p>DHA is an omega-3 fatty acid. Ours comes from algae oil, so it's vegan and fish-free, with no fishy taste.</p>
          <dl class="inside-hero__facts"><div><dt>Source</dt><dd>Algal oil</dd></div><div><dt>Per Chovies</dt><dd>250 mg DHA</dd></div><div><dt>Daily amount</dt><dd>One Chovies</dd></div><div><dt>Ages</dt><dd>4–12</dd></div></dl>
        </article>
        <article class="inside-card inside-card--peach reveal"><h3>Tropical flavour</h3><p>A soft mango and passion fruit bite kids actually look forward to.</p></article>
        <article class="inside-card inside-card--mint reveal"><h3>Vegan shell</h3><p>Gelatin-free, so Chovies suit vegetarian, vegan and halal families.<sup>†</sup></p></article>
        <article class="inside-card inside-card--sky reveal"><h3>Nitrogen sachet</h3><p>Not an ingredient, but it matters: every Chovies is sealed alone with oxygen below 1%.</p></article>
      </div>
    </section>

    <section class="section free-from">
      <div class="container">
        <div class="section-head reveal"><span class="eyebrow eyebrow--tang">Left out</span><h2>What you won't find.</h2></div>
        <ul class="free-from__list reveal">
          <li><span>{CHECK}</span>Fish or fish oil</li><li><span>{CHECK}</span>Gelatin<sup>†</sup></li><li><span>{CHECK}</span>GMO ingredients<sup>†</sup></li><li><span>{CHECK}</span>Fishy aftertaste</li><li><span>{CHECK}</span>Capsules to swallow</li><li><span>{CHECK}</span>A tub opened every morning</li>
        </ul>
      </div>
    </section>

    <section class="section label-sec">
      <div class="container label-sec__grid">
        <div class="reveal">
          <span class="eyebrow eyebrow--sky">Full label</span>
          <h2>Ingredients &amp; nutrition</h2>
          <p class="lede-sm">The full ingredient list, allergen information and nutrition table will appear here exactly as printed on the pack.</p>
          <p class="small muted">Food supplements should not replace a varied, balanced diet and healthy lifestyle. Do not exceed one Chovies a day. Keep out of reach of young children.</p>
        </div>
        <div class="label-card reveal">
          <div class="label-card__head"><b>Nutrition</b><span>Per Chovies</span></div>
          <div class="label-card__row"><span>DHA (from algal oil)</span><b>250 mg<sup>†</sup></b></div>
          <div class="label-card__row is-ph"><span>Energy</span><b>To be confirmed</b></div>
          <div class="label-card__row is-ph"><span>Fat</span><b>To be confirmed</b></div>
          <div class="label-card__row is-ph"><span>Carbohydrate, of which sugars</span><b>To be confirmed</b></div>
          <div class="label-card__ingr is-ph"><b>Ingredients:</b> final list from the product specification.</div>
          <div class="label-card__ingr is-ph"><b>Allergens:</b> final statement from the product specification.</div>
        </div>
      </div>
    </section>
""" + cta()
    return page("What's inside · Chovies", "What's inside Chovies: 250 mg algal DHA in a vegan, tropical bite, sealed in nitrogen foil.", body)

POSTS = [
    ("Routines", "The two-minute DHA morning routine", "How to make one Chovies a day stick, from the breakfast table to the school bag.", I["breakfast"], "4 min"),
    ("Picky eaters", "When the fish fingers stay on the plate", "Gentle, pressure-free ideas for children who push certain foods away.", I["plate"], "6 min"),
    ("DHA basics", "What is DHA, and where does it come from?", "Fish get their DHA from algae. Here's what that means for your family.", I["algae"], "5 min"),
    ("Lunchboxes", "Five bright lunchbox ideas for the school week", "Colourful, easy combinations that come home eaten.", I["lunchbox"], "3 min"),
    ("Routines", "Packing for school without the morning rush", "A calm checklist for busy weekday mornings.", I["bag"], "4 min"),
    ("Behind the pack", "Why every Chovies is sealed on its own", "Oxygen, nitrogen and why we skipped the tub.", I["sachet"], "3 min"),
]

def journal():
    feat = POSTS[2]
    cards = "".join(f"""
          <article class="post reveal" data-cat="{c}"><a href="article.html" class="post__img"><img src="{img}" alt="" loading="lazy" /></a><div class="post__body"><span class="post__cat">{c} · {t}</span><h3><a href="article.html">{h}</a></h3><p>{p}</p></div></article>""" for c, h, p, img, t in POSTS)
    cats = sorted(set(p[0] for p in POSTS))
    chips = '<button class="chip is-on" data-f="all">All</button>' + "".join(f'<button class="chip" data-f="{c}">{c}</button>' for c in cats)
    body = f"""
    <section class="jhead">
      <div class="container">
        {crumbs((None, "Journal"))}
        <div class="jhead__row"><div><span class="eyebrow eyebrow--sky">The Chovies Journal</span><h1>Small ideas for calmer mornings.</h1></div><p>Routines, lunchboxes and honest answers for parents of 4 to 12 year olds.</p></div>
        <a href="article.html" class="jfeat reveal">
          <img src="{I['lunchbox']}" alt="" />
          <div class="jfeat__copy"><span class="post__cat">Featured · {feat[0]} · {feat[4]}</span><h2>{feat[1]}</h2><p>{feat[2]}</p><span class="link-arrow">Read the article <svg><use href="#i-arrow"/></svg></span></div>
        </a>
      </div>
    </section>
    <section class="section jlist">
      <div class="container">
        <div class="chips" data-filter-posts>{chips}</div>
        <div class="post-grid">{cards}
        </div>
      </div>
    </section>
    <section class="section news-band">
      <div class="container news-band__card reveal">
        <div><span class="eyebrow">The list</span><h2>One useful email a fortnight.</h2><p>Routine tips, new articles and 10% off your first order.</p></div>
        <form class="newsletter newsletter--light" data-newsletter><input type="email" placeholder="Your email" aria-label="Email address" required /><button class="btn btn--navy" type="submit">Join</button></form>
      </div>
    </section>
"""
    return page("Journal · Chovies", "The Chovies Journal: routines, lunchboxes and honest answers for parents.", body)

def article():
    body = f"""
    <article class="art">
      <header class="art__head container">
        {crumbs(("journal.html", "Journal"), (None, "DHA basics"))}
        <span class="post__cat">DHA basics · 5 min read</span>
        <h1>What is DHA, and where does it come from?</h1>
        <p class="art__dek">Fish are famous for it, but they don't make it themselves. Here's the short version for busy parents.</p>
        <div class="art__meta"><span class="art__avatar">C</span><span>The Chovies team</span><span>·</span><span>8 December 2026</span></div>
      </header>
      <figure class="art__hero container"><img src="{I['algae']}" alt="A glass flask of green algae" /></figure>
      <div class="art__body container">
        <aside class="art__toc"><b>In this article</b><a href="#a1">What DHA is</a><a href="#a2">Where it comes from</a><a href="#a3">Why algae</a><a href="#a4">How Chovies fit in</a></aside>
        <div class="prose">
          <h2 id="a1">What DHA is</h2>
          <p>DHA (docosahexaenoic acid) is a type of omega-3 fatty acid. It's found naturally in foods like oily fish, and in smaller amounts in some eggs and fortified foods.</p>
          <h2 id="a2">Where it comes from</h2>
          <p>Here's the part most people don't know: fish don't make DHA themselves. They get it by eating algae, or by eating smaller fish that ate algae. Algae are the original source.</p>
          <blockquote>Going straight to algae skips the fish, and the fishy taste, entirely.</blockquote>
          <h2 id="a3">Why algae</h2>
          <p>Algal oil is grown in controlled conditions, which makes it naturally vegan and free from fish. For children who won't eat fish, it's a simple way to get DHA into the routine without changing what's on their plate.</p>
          <h2 id="a4">How Chovies fit in</h2>
          <p>Each Chovies contains 250 mg of algal DHA<sup>†</sup> in a soft, tropical bite, sealed in its own nitrogen-flushed sachet. One a day, for ages 4 to 12.</p>
          <p class="small muted">Food supplements should not replace a varied, balanced diet and healthy lifestyle. If you have questions about your child's diet, speak to your GP or pharmacist.</p>
          <div class="art__cta"><img src="{I['pouch']}" alt="" /><div><b>Try Chovies for a week</b><span>7 Chovies, one-off, £7.99</span></div><button class="btn btn--primary btn--sm" data-add="trial"><span>Add to cart</span></button></div>
        </div>
      </div>
    </article>
    <section class="section jlist jlist--more">
      <div class="container">
        <div class="section-head section-head--row"><div><span class="eyebrow eyebrow--sky">Keep reading</span><h2>More from the Journal</h2></div><a href="journal.html" class="link-arrow">All articles <svg><use href="#i-arrow"/></svg></a></div>
        <div class="post-grid">""" + "".join(f"""
          <article class="post reveal"><a href="article.html" class="post__img"><img src="{img}" alt="" loading="lazy" /></a><div class="post__body"><span class="post__cat">{c} · {t}</span><h3><a href="article.html">{h}</a></h3><p>{p}</p></div></article>""" for c, h, p, img, t in (POSTS[0], POSTS[3], POSTS[5])) + """
        </div>
      </div>
    </section>
"""
    return page("What is DHA, and where does it come from? · Chovies Journal", "Fish don't make DHA themselves. Here's where it really comes from.", body)

FAQS = [
    ("Product", [
        ("Is there any fish in Chovies?", "No. Our DHA comes from algae, the same place fish get theirs. There is no fish oil in Chovies."),
        ("How much DHA is in each Chovies?", "Each Chovies contains 250 mg of algal DHA.†"),
        ("Are Chovies vegan?", "Yes. The DHA is from algae and the shell is gelatin-free. Chovies are also suitable for halal diets.†"),
        ("What do they taste like?", "A soft, tropical mango and passion fruit bite, with no fishy aftertaste."),
    ]),
    ("Taking Chovies", [
        ("How many should my child have?", "One Chovies a day. Each one is sealed in its own sachet, so there's nothing to measure."),
        ("What age are Chovies for?", "Chovies are made for children aged 4 to 12. Please supervise younger children while they chew, and check with your GP or pharmacist if you have any questions."),
        ("When is the best time to take one?", "Whenever suits your routine. Most families make it part of breakfast."),
        ("How should I store them?", "Somewhere cool and dry, out of direct sunlight and out of reach of young children. Each sachet stays sealed until you open it."),
    ]),
    ("Orders &amp; delivery", [
        ("How much is delivery?", "UK delivery is free on orders over £30. Below that, standard tracked delivery is £3.49."),
        ("How long will my order take?", "We dispatch within 1 working day, and most UK orders arrive within 2–3 working days."),
        ("Do you deliver outside the UK?", "Not yet. We'll announce new countries on our newsletter first."),
    ]),
    ("Subscriptions", [
        ("How does the subscription work?", "Save 15% with a delivery every 28 days. Skip, pause or cancel anytime from your account."),
        ("Can I cancel anytime?", "Yes. There's no minimum term. Cancel before your next billing date and you won't be charged again."),
        ("Will I get a reminder before I'm charged?", "Yes, we email you 3 days before every renewal."),
    ]),
    ("Returns", [
        ("What if my child doesn't like them?", "Tell us within 30 days of your first order and we'll make it right with our happy guarantee."),
        ("Can I return an opened pack?", "For hygiene reasons we can't resell opened food supplements, but our happy guarantee still covers your first order. See our returns policy for details."),
    ]),
]

def faq():
    nav = "".join(f'<a href="#faq-{k}" class="{"is-on" if k == 0 else ""}">{t}</a>' for k, (t, _) in enumerate(FAQS))
    groups = "".join(f"""
          <div class="faq-group" id="faq-{k}"><h2>{t}</h2><div class="accordion accordion--lg" data-accordion>""" + "".join(
        f'<details><summary>{q}<svg><use href="#i-plus"/></svg></summary><div class="accordion__body"><p>{a.replace("†", "<sup>†</sup>")}</p></div></details>' for q, a in qs) + "</div></div>" for k, (t, qs) in enumerate(FAQS))
    body = hero("Help centre", "Questions, answered.", "Everything parents ask us about Chovies, delivery and subscriptions.",
                tone="sky", crumb=crumbs((None, "FAQs")),
                extra='<label class="faq-search"><svg><use href="#i-search"/></svg><input type="search" placeholder="Search questions" data-faq-search aria-label="Search questions" /></label>')
    body += f"""
    <section class="section faqpage">
      <div class="container faqpage__grid">
        <nav class="side-nav" aria-label="FAQ topics" data-spy>{nav}</nav>
        <div class="faqpage__groups">{groups}
          <p class="faq-empty" data-faq-empty hidden>No questions match that search. <a class="link-u" href="contact.html">Ask us instead</a>.</p>
        </div>
      </div>
    </section>
    <section class="section help-band">
      <div class="container help-band__grid">
        <a href="contact.html" class="help-card reveal"><span class="perk__icon perk__icon--sky"><svg><use href="#i-mail"/></svg></span><b>Email us</b><span>We reply within 1 working day</span></a>
        <a href="account.html" class="help-card reveal"><span class="perk__icon perk__icon--peach"><svg><use href="#i-repeat"/></svg></span><b>Manage subscription</b><span>Skip, pause or cancel</span></a>
        <a href="shipping.html" class="help-card reveal"><span class="perk__icon perk__icon--mint"><svg><use href="#i-truck"/></svg></span><b>Delivery info</b><span>Times, costs and tracking</span></a>
      </div>
    </section>
"""
    return page("FAQs · Chovies", "Answers to common questions about Chovies, delivery, subscriptions and returns.", body, active="faq.html")

def contact():
    body = hero("Contact", "Real humans, happy to help.", "Questions about Chovies, your order or your subscription? Send us a note and we'll get back to you within one working day.",
                tone="peach", crumb=crumbs((None, "Contact")), img=I["desk"], img_alt="A parent typing on a laptop")
    body += """
    <section class="section">
      <div class="container contact__grid">
        <form class="contact-form reveal" data-contact>
          <h2>Send us a message</h2>
          <div class="field-row"><label class="field"><span>Your name</span><input type="text" autocomplete="name" required /></label><label class="field"><span>Email</span><input type="email" autocomplete="email" required /></label></div>
          <div class="field-row"><label class="field"><span>Topic</span><select><option>A question about Chovies</option><option>My order</option><option>My subscription</option><option>Returns &amp; refunds</option><option>Certificate of analysis</option><option>Wholesale &amp; press</option><option>Something else</option></select></label><label class="field"><span>Order number (optional)</span><input type="text" placeholder="#1001" /></label></div>
          <label class="field"><span>Message</span><textarea rows="6" required></textarea></label>
          <label class="check"><input type="checkbox" required /><span>I agree to Chovies using these details to reply to me, as set out in the <a class="link-u" href="privacy.html">privacy policy</a>.</span></label>
          <button class="btn btn--primary" type="submit">Send message <svg><use href="#i-arrow"/></svg></button>
          <p class="contact-form__ok" data-contact-ok hidden>Thanks! Your message is on its way. We'll reply within one working day.</p>
        </form>
        <aside class="contact-side">
          <div class="contact-card reveal"><span class="perk__icon perk__icon--sky"><svg><use href="#i-mail"/></svg></span><div><b>Email</b><a href="mailto:hello@chovies.co.uk">hello@chovies.co.uk</a></div></div>
          <div class="contact-card reveal"><span class="perk__icon perk__icon--mint"><svg><use href="#i-clock"/></svg></span><div><b>Opening hours</b><span>Monday to Friday, 9am–5pm (UK)</span></div></div>
          <div class="contact-card reveal"><span class="perk__icon perk__icon--peach"><svg><use href="#i-pin"/></svg></span><div><b>Registered office</b><span>[Company name] Ltd, [address], United Kingdom</span></div></div>
          <a href="faq.html" class="contact-faq reveal"><b>Quick answer?</b><span>Most questions are answered in our FAQs.</span><span class="link-arrow">Visit the help centre <svg><use href="#i-arrow"/></svg></span></a>
        </aside>
      </div>
    </section>
"""
    return page("Contact · Chovies", "Contact the Chovies team about products, orders and subscriptions.", body)

PAGES = {"about.html": about, "process.html": process, "ingredients.html": ingredients, "journal.html": journal,
         "article.html": article, "faq.html": faq, "contact.html": contact}
