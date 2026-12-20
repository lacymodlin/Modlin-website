"""Ongoing offers for past clients. Each one becomes /<slug>/ (linked from the client portal's
"Continue to work with me" section). They are noindex and left out of the sitemap and nav for now,
since Lacy hasn't decided whether to show pricing publicly.
tiers: (tag, name, price, per, pitch, [items], popular)."""
import html
esc = lambda t: html.escape(t, quote=True)

DISCOVERY = 'https://calendar.app.google/HnmJ462Fce4tVTCG9'

OFFERS = [
    {
        "slug": "monthly-social",
        "title": "Monthly Social Media Design",
        "desc": "Fresh, on-brand social media posts designed for you every month. Plans from $595/month for natural beauty and wellness brands.",
        "eyebrow": "Monthly social media design",
        "h1": "Fresh, on-brand posts every month, without the scramble.",
        "lede": "You have a brand you love. Now keep it showing up. Each month I design a batch of posts in your brand's look, so your feed stays polished and consistent while you run your business.",
        "tiers": [
            ("Start here", "Starter", "$595", "/month", "A steady, polished presence.", [
                "8 feed posts a month (about 2 a week)",
                "30-minute planning call each month",
                "1 round of revisions per batch",
                "Sized for Instagram, Facebook and LinkedIn",
            ], False),
            ("Most popular", "Growth", "$895", "/month", "Show up more and give stories some love.", [
                "12 feed posts a month (about 3 a week)",
                "4 story graphics",
                "Everything in Starter",
            ], True),
            ("All in", "Signature", "$1,295", "/month", "For launches, busy seasons and growing brands.", [
                "16 feed posts a month, including 2 carousels",
                "8 story graphics",
                "Everything in Growth",
            ], False),
        ],
        "addon": "Want the words done too? Add captions written in your brand voice for $150/month.",
        "steps_title": "How each month works",
        "steps": [
            ("Plan", "We hop on a 30-minute call to map out the month: launches, sales, seasonal moments and anything you want to share."),
            ("Design &amp; review", "I design the whole batch in your brand. You get one round of edits to make sure every post feels right."),
            ("Post", "Your finished, ready-to-post files arrive before the month starts, so you can schedule them in one sitting."),
        ],
        "uses": None,
        "fine": [
            "3-month minimum, then month to month. Cancel anytime with 30 days' notice.",
            "Billed automatically each month.",
            "Posts don't roll over to the next month.",
            "I design with your product photos and brand assets. Photo shoots, video and posting or scheduling aren't included.",
        ],
        "cta_h": "Ready to keep your brand showing up?",
        "cta_p": "Pick your plan and send this short form. There's nothing to pay today: I'll email you a simple agreement and your first invoice to get us started.",
        "form": "monthly-social-signup",
    },
    {
        "slug": "brand-care",
        "title": "Brand Care: Ongoing Design Support",
        "desc": "A designer on call for your brand. Monthly design hours for flyers, label updates, business cards, social graphics and more. From $440/month.",
        "eyebrow": "Brand care",
        "h1": "A designer on call for your brand.",
        "lede": "After launch, the little things keep coming: a sale flyer, a label update, cards for a new hire. Brand Care gives you a set amount of my design time each month, so those pieces get done right and stay on brand, without starting a whole new project.",
        "tiers": [
            ("Light support", "Essentials", "$440", "/month", "For the occasional update or two.", [
                "4 design hours each month",
                "Send requests anytime by email",
                "Most requests done in 3 business days",
                "Unused hours roll over for 1 month",
            ], False),
            ("Most popular", "Plus", "$840", "/month", "For brands with something new every week.", [
                "8 design hours each month",
                "Your requests go first in my queue",
                "Everything in Essentials",
            ], True),
        ],
        "addon": None,
        "steps_title": "Send it, I design it, done",
        "steps": [
            ("Send a request", "Email me what you need, with any details, text or photos. No forms or meetings required."),
            ("I design it", "I get to work in your brand style and send it over for a quick review, usually within 3 business days."),
            ("Get your files", "You get final files ready for print or web, and I track your hours so you always know where you stand."),
        ],
        "uses": [
            "Sale and event flyers", "Product label and packaging updates", "Business cards for new team members",
            "Social graphics and template tweaks", "Email headers and newsletter graphics", "Website text and photo updates",
            "Menus, price lists and signage", "Presentation and pitch deck slides",
        ],
        "fine": [
            "3-month minimum, then month to month. Cancel anytime with 30 days' notice.",
            "Billed automatically each month.",
            "Bigger projects, like a new product line's packaging, are quoted separately.",
            "Printing costs are billed separately.",
        ],
        "cta_h": "Keep your brand looking its best.",
        "cta_p": "Pick your plan and send this short form. There's nothing to pay today: I'll email you a simple agreement and your first invoice to get us started.",
        "form": "brand-care-signup",
    },
]


def offer_page(o):
    def tier(t):
        tag, name, price, per, pitch, items, pop = t
        lis = ''.join(f'<li>{esc(i)}</li>' for i in items)
        sprig = '<svg class="sprig" width="100%" height="100%" aria-hidden="true"><rect width="100%" height="100%" fill="url(#sprig)"/></svg>' if pop else ''
        btn = f'<a class="btn{"" if pop else " btn-line"}" href="#signup" data-plan="{esc(name)}">Choose {esc(name)}</a>'
        return (f'<article class="tier{" pop" if pop else ""}">{sprig}<p class="tag">{esc(tag)}</p><h3>{esc(name)}</h3>'
                f'<p class="price"><b>{price}<small>{per}</small></b></p><p class="pitch">{esc(pitch)}</p><ul>{lis}</ul>{btn}</article>')
    tiers = ''.join(tier(t) for t in o['tiers'])
    two = ' two' if len(o['tiers']) == 2 else ''
    addon = f'<p class="addon">{esc(o["addon"])}</p>' if o['addon'] else ''
    steps = ''.join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in o['steps'])
    uses = ''
    if o['uses']:
        uses = ('<section class="block uses"><div class="wrap"><div class="head"><div><p class="eyebrow">What you can use it for</p>'
                '<h2>Anything your brand needs, big or small</h2></div></div><ul class="use-list">'
                + ''.join(f'<li>{esc(u)}</li>' for u in o['uses']) + '</ul></div></section>')
    fine = ''.join(f'<li>{esc(f)}</li>' for f in o['fine'])
    return f"""<main class="offer">
  <section class="offer-hero"><div class="wrap">
    <p class="eyebrow">{esc(o['eyebrow'])}</p>
    <h1>{esc(o['h1'])}</h1>
    <p class="lede">{esc(o['lede'])}</p>
    <div class="ctas"><a class="btn btn-fill" href="#plans">See the plans</a><a class="btn btn-line" href="{DISCOVERY}" rel="noopener" target="_blank">Book a quick call</a></div>
  </div></section>
  <section class="block services" id="plans"><div class="wrap">
    <div class="head"><div><p class="eyebrow">Plans</p><h2>Pick what fits this season</h2></div><p>Change plans anytime as your business grows. Returning clients and nonprofits get 5% off.</p></div>
    <div class="tiers{two}">{tiers}</div>
    {addon}
  </div></section>
  {uses}
  <section class="block"><div class="wrap">
    <div class="head"><div><p class="eyebrow">How it works</p><h2>{o['steps_title']}</h2></div></div>
    <ol class="steps">{steps}</ol>
  </div></section>
  <section class="block good"><div class="wrap">
    <div class="head"><div><p class="eyebrow">Good to know</p><h2>The details</h2></div></div>
    <ul class="fine-list">{fine}</ul>
  </div></section>
  <div class="wrap" style="padding-bottom:clamp(48px,7vw,88px)">
    <section class="cta-band signup" id="signup">
      <svg class="sprig" width="100%" height="100%" aria-hidden="true"><rect width="100%" height="100%" fill="url(#sprig)"/></svg>
      <div class="signup-copy">
        <p class="eyebrow" style="color:var(--ivory)">Sign up</p>
        <h2>{esc(o['cta_h'])}</h2>
        <p>{esc(o['cta_p'])}</p>
        <p class="small">Not sure which plan fits? <a href="{DISCOVERY}" rel="noopener" target="_blank">Book a quick call</a> and we'll figure it out together.</p>
      </div>
      {signup_form(o)}
    </section>
  </div>
<script>
document.querySelectorAll('a[data-plan]').forEach(function(a){{a.addEventListener('click',function(){{
  var r=document.querySelector('#signup input[name="Plan"][data-plan="'+a.dataset.plan+'"]');if(r)r.checked=true;}})}});
</script>
</main>"""


def signup_form(o):
    """Netlify form. Field names are what the Zapier workflow reads: Name, Email, Business name, Plan, Captions add-on, Notes."""
    plans = ''.join(
        f'<label><input type="radio" name="Plan" value="{esc(n)} ({p}{per})" data-plan="{esc(n)}" required>{esc(n)} · {p}{per}</label>'
        for _, n, p, per, *_ in o['tiers'])
    captions = ('<div class="f full"><span class="lbl">Add-on</span><div class="chips"><label><input type="checkbox" name="Captions add-on" value="Yes (+$150/month)">'
                'Captions written for me (+$150/month)</label></div></div>') if o.get('addon') else ''
    return f'''<form name="{o['form']}" method="POST" action="/thanks/signup/" data-netlify="true" netlify-honeypot="company_website">
        <input type="hidden" name="form-name" value="{o['form']}">
        <input type="hidden" name="Offer" value="{esc(o['title'].split(':')[0])}">
        <p class="hp"><label>Leave this empty <input name="company_website" tabindex="-1" autocomplete="off"></label></p>
        <div class="f"><label for="su-name">Your name</label><input id="su-name" name="Name" autocomplete="name" required></div>
        <div class="f"><label for="su-email">Email</label><input id="su-email" name="Email" type="email" autocomplete="email" required></div>
        <div class="f full"><label for="su-biz">Business name</label><input id="su-biz" name="Business name" autocomplete="organization" required></div>
        <div class="f full"><span class="lbl">Your plan</span><div class="chips">{plans}</div></div>
        {captions}
        <div class="f full"><label for="su-notes">Anything I should know? <span style="font-weight:400">(optional)</span></label><textarea id="su-notes" name="Notes" placeholder="Start date, upcoming launches, questions..."></textarea></div>
        <button class="btn btn-fill" type="submit">Sign me up</button>
      </form>'''


SIGNUP_THANKS = '''<main><div class="wrap"><section class="simple">
<p class="eyebrow">Sign-up received</p><h1>You're in! I can't wait to keep building your brand.</h1>
<p>I'll email you a simple agreement and your first invoice soon. Once those are done, we'll set up your first month.</p>
<a class="btn btn-fill" href="/">Back to the home page</a></section></div></main>'''
