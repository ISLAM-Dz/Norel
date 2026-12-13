import os, html
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
IMG = ROOT + 'assets/images/'
EMAIL = 'studio@replace-with-your-email.example'
SUBJ = 'Renovation%20Inquiry%20%E2%80%94%20NOREL'
MAILTO = f'mailto:{EMAIL}?subject={SUBJ}'


def dims(p):
    return Image.open(IMG + p).size


def img(p, alt, pre, cls='', eager=False, prio=False, sizes=None):
    w, h = dims(p)
    a = f'<img src="{pre}assets/images/{p}" alt="{html.escape(alt, quote=True)}" width="{w}" height="{h}"'
    if cls:
        a += f' class="{cls}"'
    a += ' loading="eager"' if eager else ' loading="lazy"'
    a += ' decoding="async"'
    if prio:
        a += ' fetchpriority="high"'
    return a + '>'


def icon(name, cls='icon'):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6"/></symbol>
<symbol id="i-arrow-ur" viewBox="0 0 24 24"><path d="M7 17 17 7M8 7h9v9"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M3 8h18M3 16h18"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path d="M5 5l14 14M19 5 5 19"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-chev-l" viewBox="0 0 24 24"><path d="m15 5-7 7 7 7"/></symbol>
<symbol id="i-chev-r" viewBox="0 0 24 24"><path d="m9 5 7 7-7 7"/></symbol>
<symbol id="i-drag" viewBox="0 0 24 24"><path d="m8 7-5 5 5 5M16 7l5 5-5 5"/></symbol>
</defs></svg>'''

PROJECTS = [
    dict(id='alder-house', slug='alder', no='01', name='THE ALDER HOUSE', cat='kitchens', catlabel='Kitchens',
         tag='Contemporary warmth.', pal=['#151515', '#F4EFE4', '#BDB5A8'], paltext='Black × Ivory × Natural Stone',
         desc='An enclosed, dated kitchen reimagined in crisp daylight with matte black cabinetry, an ivory plaster hood, a thick natural stone island, and warm metallic details—balancing bold architectural contrast with everyday warmth.',
         mats=['Matte Black Millwork', 'Natural Stone', 'Warm Brass'],
         before='A dated enclosed kitchen with dark wood cabinets, beige tile backsplash and a small window above the sink',
         after='The Alder House kitchen after renovation: matte black cabinetry, a thick stone island with cream stools, and brass pendant lights'),
    dict(id='stillwater-bath', slug='stillwater', no='02', name='THE STILLWATER BATH', cat='bathrooms', catlabel='Bathrooms',
         tag='A quieter kind of luxury.', pal=['#B86B4B', '#F1E6D2', '#B87333'], paltext='Terracotta × Cream × Copper',
         desc='A compartmentalized 1990s bathroom transformed with earthy terracotta limewash walls, warm cream stone, brushed copper fixtures, and atmospheric ambient lighting—turning a daily routine into a warm, tactile retreat.',
         mats=['Terracotta Limewash', 'Cream Stone', 'Brushed Copper'],
         before='A 1990s bathroom with beige tile, a sliding glass shower door and a white vanity under a bar of vanity lights',
         after='The Stillwater Bath after renovation: terracotta limewash walls, an arched backlit mirror and a fluted wood vanity with copper fixtures'),
    dict(id='oakline-residence', slug='oakline', no='03', name='THE OAKLINE RESIDENCE', cat='whole-home', catlabel='Whole Home',
         tag='Natural harmony.', pal=['#6B7048', '#5A3E2B', '#EFE6D3'], paltext='Olive × Walnut × Cream',
         desc='Fragmented living and dining rooms unified with rich walnut flooring, olive green architectural accents, cream curved upholstery, and natural stone—creating a grounded, organic residence bathed in afternoon sunlight.',
         mats=['Rich Walnut', 'Olive Green', 'Natural Stone'],
         before='A living and dining area with a plaid sofa, recliners and dated furniture on warm wood floors',
         after='The Oakline Residence after renovation: an open living and dining room with cream curved seating, olive green accents and afternoon sunlight'),
    dict(id='slow-house', slug='slow', no='04', name='THE SLOW HOUSE', cat='living-spaces', catlabel='Living Spaces',
         tag='Timeless simplicity.', pal=['#B4531F', '#34332F', '#8A5A3A'], paltext='Burnt Orange × Charcoal × Warm Wood',
         desc='An uninspired living room transformed with a deep burnt orange velvet sofa, charcoal walls, matte black sculptural tables, and warm walnut wood—layered with amber ambient lighting for cozy evening relaxation.',
         mats=['Burnt Orange Velvet', 'Charcoal Plaster', 'Matte Black Metal'],
         before='A living room with a brown sectional, a ceiling fan and pale yellow walls',
         after='The Slow House after renovation: a burnt orange velvet sofa, charcoal armchairs, abstract artwork and warm wood shelving'),
    dict(id='luma-kitchen', slug='luma', no='05', name='THE LUMA KITCHEN', cat='kitchens', catlabel='Kitchens',
         tag='Color, with intention.', pal=['#234A3C', '#EFE6D4', '#B08D4A'], paltext='Forest Green × Cream × Brass',
         desc='A narrow galley kitchen reconfigured with deep forest green cabinetry, honed cream stone countertops, subtle brushed brass hardware, and matte black designer lighting—bringing rich color and crisp daylight into the workspace.',
         mats=['Forest Green Millwork', 'Cream Stone', 'Brushed Brass'],
         before='A narrow galley kitchen with cream cabinets, white appliances and a patterned vinyl floor',
         after='The Luma Kitchen after renovation: deep forest green cabinetry, cream stone counters, brass hardware and pendant lights'),
    dict(id='solace-bath', slug='solace', no='06', name='THE SOLACE BATH', cat='bathrooms', catlabel='Bathrooms',
         tag='Quiet drama after dark.', pal=['#14120F', '#3A3A38', '#D9972B'], paltext='Black × Charcoal × Amber',
         desc='A compact bath transformed into a moody nighttime sanctuary. Dark charcoal stone, matte black fixtures, deep grey surfaces, and warm amber indirect lighting create quiet architectural drama after dark.',
         mats=['Charcoal Stone', 'Matte Black', 'Amber Indirect Light'],
         before='A compact bathroom with grey wall tile, a white vanity and tub, and a radiator beside the window',
         after='The Solace Bath after renovation: charcoal stone walls, a backlit mirror, matte black fixtures and warm amber lighting at night'),
    dict(id='sunday-residence', slug='sunday', no='07', name='THE SUNDAY RESIDENCE', cat='whole-home', catlabel='Whole Home',
         tag='Warm after sunset.', pal=['#3B2A22', '#B8603E', '#D9972B'], paltext='Espresso × Terracotta × Amber',
         desc='Disconnected rooms opened into an inviting evening residence. Rich warm walnut paneling, terracotta accents, dark designer seating, and layered amber lamps and sconces fill the space with warmth after sunset.',
         mats=['Warm Walnut', 'Terracotta Accents', 'Dark Seating'],
         before='A living and dining space with dated wood furniture, a patterned sofa and a wall air-conditioning unit',
         after='The Sunday Residence after renovation: an evening living and dining room with terracotta curtains, a cream sofa and amber lamps'),
    dict(id='haven-suite', slug='haven', no='08', name='THE HAVEN SUITE', cat='living-spaces', catlabel='Living Spaces',
         tag='An evening retreat.', pal=['#1D2B4A', '#A24B2E', '#E9B872'], paltext='Deep Navy × Rust × Warm Light',
         desc='A standard primary bedroom transformed into a cozy, sophisticated nighttime sanctuary. Deep navy walls, charcoal wool textures, rust-colored linen bedding, and warm bedside lamps create an intimate evening retreat.',
         mats=['Deep Navy', 'Rust Linen', 'Charcoal Wool'],
         before='A primary bedroom with a wooden bed, beige walls and a tall wardrobe',
         after='The Haven Suite after renovation: deep navy walls, a tufted headboard, rust linen bedding and warm bedside lamps'),
]
PBY = {p['id']: p for p in PROJECTS}


# ---------------------------------------------------------------------------
# Shared partials
# ---------------------------------------------------------------------------
def head(pre, title, desc, ogimg, extra='', page_css=True):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<meta name="theme-color" content="#F6F3ED">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NOREL">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:image" content="{pre}assets/images/{ogimg}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}assets/icons/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}assets/fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/instrument-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add("js");</script>
<link rel="stylesheet" href="{pre}assets/css/main.css">
<link rel="stylesheet" href="{pre}assets/css/components.css">
<link rel="stylesheet" href="{pre}assets/css/responsive.css">
{extra}</head>
'''


NAV = [('Home', 'index.html'), ('Work', 'work.html'), ('Services', 'services.html'), ('Approach', 'approach.html')]


def header(pre, current, over_hero=False, home=False):
    studio = '#studio' if home else f'{pre}index.html#studio'
    def item(label, href, cur):
        c = ' aria-current="page"' if cur else ''
        return f'<li><a class="nav-link" href="{pre}{href}"{c}>{label}</a></li>'
    desk = ''.join(item(l, h, current == l) for l, h in NAV)
    desk += f'<li><a class="nav-link" href="{studio}">Studio</a></li>'
    mob = ''
    for l, h in NAV:
        c = ' aria-current="page"' if current == l else ''
        mob += f'<li><a class="mobile-menu__link" href="{pre}{h}"{c}>{l}</a></li>'
    mob += f'<li><a class="mobile-menu__link" href="{studio}">Studio</a></li>'
    mob += '<li><a class="mobile-menu__link" href="#contact">Let’s Talk</a></li>'
    oh = ' data-over-hero="true"' if over_hero else ''
    return f'''<body>
<a class="skip-link" href="#main">Skip to content</a>
{SPRITE}
<header class="site-header"{oh}>
  <div class="container site-header__inner">
    <a class="brand" href="{pre}index.html" aria-label="NOREL — home">NOREL</a>
    <nav class="primary-nav" aria-label="Primary">
      <ul class="primary-nav__list">{desk}</ul>
      <a class="nav-cta" href="#contact">Let’s Talk</a>
    </nav>
    <button class="menu-toggle" id="menu-open" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu">{icon('menu')}</button>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu" role="dialog" aria-modal="true" aria-label="Site menu">
  <div class="mobile-menu__top">
    <a class="brand" href="{pre}index.html" aria-label="NOREL — home">NOREL</a>
    <button class="menu-toggle" id="menu-close" type="button" aria-label="Close menu" style="display:inline-flex">{icon('close')}</button>
  </div>
  <nav aria-label="Mobile"><ul class="mobile-menu__list">{mob}</ul></nav>
  <p class="mobile-menu__foot">Thoughtful renovations. Better living.</p>
</div>
'''


def cta(pre, img_html='', cls='', eyebrow='Start a conversation'):
    media = f'<div class="cta__media">{img_html}</div>' if img_html else ''
    return f'''<section class="cta {cls}" id="contact" aria-labelledby="contact-title">
  {media}
  <div class="container cta__inner" data-reveal>
    <span class="eyebrow eyebrow--rule">{eyebrow}</span>
    <h2 class="display-md" id="contact-title">Your home has more to become.</h2>
    <p>Every great transformation begins with an idea. Let’s imagine what’s possible.</p>
    <a class="btn btn--light" href="{MAILTO}" data-mailto>Let’s Talk {icon('arrow')}</a>
  </div>
</section>
'''


def footer(pre, home=False):
    studio = '#studio' if home else f'{pre}index.html#studio'
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="site-footer__grid">
      <div>
        <a class="brand" href="{pre}index.html">NOREL</a>
        <p class="site-footer__tag">Thoughtful renovations. Better living.</p>
        <p class="muted" style="margin-top:16px;max-width:340px">Residential renovation and remodeling studio focused on calm, tactile, livable homes.</p>
      </div>
      <nav aria-label="Footer">
        <h2>Navigation</h2>
        <ul>
          <li><a href="{pre}index.html">Home</a></li>
          <li><a href="{pre}work.html">Work</a></li>
          <li><a href="{pre}services.html">Services</a></li>
          <li><a href="{pre}approach.html">Approach</a></li>
          <li><a href="{studio}">Studio</a></li>
        </ul>
      </nav>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="{MAILTO}" data-mailto data-email-text>{EMAIL}</a></li>
          <li><a href="#contact">Start a conversation</a></li>
        </ul>
      </div>
      <div>
        <h2>Follow</h2>
        <ul>
          <li><span class="social is-placeholder" data-social="instagram">Instagram</span></li>
          <li><span class="social is-placeholder" data-social="pinterest">Pinterest</span></li>
          <li><span class="social is-placeholder" data-social="linkedin">LinkedIn</span></li>
        </ul>
      </div>
    </div>
    <div class="site-footer__legal">
      <span>© 2026 NOREL. All rights reserved.</span>
      <span>NOREL is a concept portfolio. Projects and client stories shown are illustrative.</span>
    </div>
  </div>
</footer>
'''


def scripts(pre, names):
    base = ['config', 'main', 'navigation'] + names
    return '\n'.join(f'<script src="{pre}assets/js/{n}.js" defer></script>' for n in base) + '\n</body>\n</html>\n'


def accordion(id_prefix, items, default=None):
    d = f' data-default-open="{default}"' if default is not None else ''
    out = f'<div class="accordion" data-accordion{d}>'
    for k, (q, a) in enumerate(items):
        out += f'''<div class="acc-item">
  <h3><button class="acc-btn" type="button" id="{id_prefix}-b{k}" aria-expanded="false" aria-controls="{id_prefix}-p{k}"><span>{q}</span>{icon('plus')}</button></h3>
  <div class="acc-panel" id="{id_prefix}-p{k}" role="region" aria-labelledby="{id_prefix}-b{k}"><div class="acc-panel__inner"><p>{a}</p></div></div>
</div>'''
    return out + '</div>'


def compare(before_src, after_src, before_alt, after_alt, label, pre, extra_cls='', hint=True):
    w, h = dims(before_src)
    return f'''<div class="compare {extra_cls}" data-compare role="slider" tabindex="0" aria-orientation="horizontal"
     aria-valuemin="0" aria-valuemax="100" aria-valuenow="50"
     aria-label="Before and after comparison: {html.escape(label, quote=True)}. Use the left and right arrow keys to move the divider.">
  <img class="compare__img compare__before" src="{pre}assets/images/{before_src}" alt="{html.escape(before_alt, quote=True)}" width="{w}" height="{h}" loading="lazy" decoding="async" draggable="false">
  <img class="compare__img compare__after" src="{pre}assets/images/{after_src}" alt="{html.escape(after_alt, quote=True)}" width="{w}" height="{h}" loading="lazy" decoding="async" draggable="false">
  <span class="compare__label compare__label--before" aria-hidden="true">Before</span>
  <span class="compare__label compare__label--after" aria-hidden="true">After</span>
  <span class="compare__handle" aria-hidden="true"><span class="compare__knob">{icon('drag')}</span></span>
  {'<span class="compare__hint" aria-hidden="true">Drag to compare</span>' if hint else ''}
</div>'''


def write(path, content):
    full = ROOT + path
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(content)


# ---------------------------------------------------------------------------
# HOME
# ---------------------------------------------------------------------------
def home():
    pre = ''
    h = head(pre, 'NOREL — Residential Renovation & Remodeling Studio',
             'NOREL is a premium residential renovation and remodeling studio. Thoughtful design, quality craftsmanship and attention to every detail for kitchens, bathrooms and whole homes.',
             'hero/home-hero.webp',
             extra='<link rel="preload" as="image" href="assets/images/hero/home-hero.webp" fetchpriority="high">\n')
    b = header(pre, 'Home', over_hero=True, home=True)
    b += '<main id="main">\n'
    b += f'''<section class="hero" id="hero" aria-labelledby="hero-title">
  <div class="hero__media">{img('hero/home-hero.webp', 'Warm contemporary open-plan living room and kitchen with curved cream seating, sheer curtains and soft daylight', pre, eager=True, prio=True)}</div>
  <div class="container hero__inner">
    <div class="hero__copy">
      <span class="eyebrow eyebrow--rule">Residential Renovation &amp; Remodeling</span>
      <h1 class="display-lg" id="hero-title">A better feeling of home.</h1>
      <p>We transform kitchens, bathrooms and living spaces through thoughtful design, quality craftsmanship and attention to every detail.</p>
      <div class="btn-row">
        <a class="btn btn--light" href="work.html">Explore our work {icon('arrow')}</a>
        <a class="btn btn--outline-light" href="#approach">Our approach</a>
      </div>
    </div>
  </div>
  <a class="hero__scroll" href="#philosophy">Scroll</a>
</section>
'''
    # Philosophy
    b += f'''<section class="section" id="philosophy" aria-labelledby="philosophy-title">
  <div class="container philosophy">
    <div class="philosophy__media" data-reveal><div class="frame frame--zoom">{img('home/philosophy.webp', 'Sculptural cream bouclé armchair beside a small stone side table in a quiet, sunlit corner', pre)}</div></div>
    <div class="philosophy__copy" data-reveal>
      <span class="eyebrow eyebrow--rule">01 / A more thoughtful approach</span>
      <h2 class="headline-lg" id="philosophy-title">Good design changes how a space looks. Thoughtful renovation changes how it feels.</h2>
      <p>At NOREL, we believe a home should be more than beautiful. It should feel right for the way you live. Every renovation begins with understanding the space, the people who use it and the small details that make everyday living better.</p>
    </div>
  </div>
</section>
'''
    # Services
    b += f'''<section class="section section--alt" id="services" aria-labelledby="services-title">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow eyebrow--rule">02 / What we do</span>
      <h2 class="display-md" id="services-title">Spaces transformed with purpose.</h2>
      <p>From individual rooms to complete residential renovations, we create thoughtful spaces that balance beauty, comfort and everyday functionality.</p>
    </div>
    <div class="services-list">
      <article class="service-row" data-reveal>
        <div class="service-row__media"><div class="frame frame--zoom">{img('home/service-kitchen.webp', 'A renovated kitchen with a stone island, cream bar stools, brass pendant and light cabinetry', pre)}</div></div>
        <div class="service-row__body">
          <span class="label-sm muted">01 — Service</span>
          <h3 class="headline-md">Kitchen Remodeling</h3>
          <p>A place where functionality meets timeless design. We transform kitchens into beautiful spaces made for everyday moments.</p>
          <a class="text-link text-link--arrow" href="services.html#kitchen-remodeling">Kitchen services {icon('arrow')}</a>
        </div>
      </article>
      <article class="service-row" data-reveal>
        <div class="service-row__media"><div class="frame frame--zoom">{img('home/service-bathroom.webp', 'A serene bathroom with a freestanding soaking tub, floating wood vanity and a softly backlit mirror', pre)}</div></div>
        <div class="service-row__body">
          <span class="label-sm muted">02 — Service</span>
          <h3 class="headline-md">Bathroom Renovation</h3>
          <p>Thoughtfully designed bathrooms that bring calm, comfort and refinement into your daily routine.</p>
          <a class="text-link text-link--arrow" href="services.html#bathroom-renovation">Bathroom services {icon('arrow')}</a>
        </div>
      </article>
      <article class="service-row" data-reveal>
        <div class="service-row__media"><div class="frame frame--zoom">{img('home/service-whole-home.webp', 'A cohesive open-concept living, dining and kitchen space with soft ivory tones and a light ceiling cove', pre)}</div></div>
        <div class="service-row__body">
          <span class="label-sm muted">03 — Service</span>
          <h3 class="headline-md">Whole-Home Transformation</h3>
          <p>A complete approach to reimagining your home, creating harmony between spaces, materials and everyday living.</p>
          <a class="text-link text-link--arrow" href="services.html#whole-home">Whole-home services {icon('arrow')}</a>
        </div>
      </article>
    </div>
  </div>
</section>
'''
    # Selected projects
    cards = ''
    for pid, imgf, alt, tag in [
        ('alder-house', 'home/card-alder.webp', 'Detail of The Alder House kitchen: a stone island with cream stools beneath brass pendant lights', 'Kitchen Remodeling'),
        ('stillwater-bath', 'home/card-stillwater.webp', 'Detail of The Stillwater Bath: terracotta wall, arched mirror and fluted wood vanity', 'Bathroom Renovation'),
        ('oakline-residence', 'home/card-oakline.webp', 'Detail of The Oakline Residence: an open dining and living area with cream curved seating, warm wood floors and daylight', 'Whole-Home Transformation'),
        ('slow-house', 'home/card-slow.webp', 'Detail of The Slow House: burnt orange velvet sofa, wood coffee table and shelving', 'Interior Renovation')]:
        p = PBY[pid]
        cards += f'''<a class="card" href="work.html#{pid}" data-category="{p['cat']}" data-reveal>
  <div class="frame frame--zoom">{img(imgf, alt, pre)}</div>
  <div class="card__meta">
    <span class="concept-label">{p['no']} · Concept Project · {tag}</span>
    <h3 class="card__title">{p['name']}</h3>
    <span class="card__tag label-sm">{p['tag']} {icon('arrow-ur')}</span>
  </div>
</a>
'''
    b += f'''<section class="section" id="work" aria-labelledby="work-title">
  <div class="container">
    <div class="projects-head">
      <div class="section-head" data-reveal>
        <span class="eyebrow eyebrow--rule">03 / A selection of our work</span>
        <h2 class="display-md" id="work-title">Spaces with a story to tell.</h2>
        <p>Every home has its own character. Explore a selection of renovation concepts shaped by thoughtful design, refined materials and a better understanding of everyday living.</p>
      </div>
      <div class="filter-pills" role="group" aria-label="Filter featured projects" data-filter-group data-target="#home-projects">
        <button class="pill" type="button" data-filter="all" aria-pressed="true">All projects</button>
        <button class="pill" type="button" data-filter="kitchens" aria-pressed="false">Kitchens</button>
        <button class="pill" type="button" data-filter="bathrooms" aria-pressed="false">Bathrooms</button>
        <button class="pill" type="button" data-filter="living-spaces" aria-pressed="false">Living spaces</button>
        <button class="pill" type="button" data-filter="whole-home" aria-pressed="false">Whole home</button>
      </div>
    </div>
    <div class="project-grid" id="home-projects" data-collapse-on-filter>
{cards}    </div>
    <div class="projects-foot">
      <a class="btn btn--ghost" href="work.html">View all projects {icon('arrow')}</a>
      <p class="note">All featured projects are concept studies.</p>
    </div>
  </div>
</section>
'''
    # Before / after
    b += f'''<section class="section section--alt" id="transformation" aria-labelledby="transformation-title">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow eyebrow--rule">04 / The art of transformation</span>
      <h2 class="display-md" id="transformation-title">The difference is in the transformation.</h2>
      <p>See how thoughtful design and careful execution can completely change the experience of a space. Drag the divider to compare.</p>
    </div>
    <div class="transformation-wrap" data-reveal>
      {compare('home/compare-before.webp', 'home/compare-after.webp',
               'A kitchen before renovation with dark oak cabinets, beige tile backsplash and patterned flooring',
               'The same kitchen after renovation with light cream cabinetry, a pale stone countertop and warm oak floors',
               'a kitchen before and after renovation', pre, 'compare--home')}
    </div>
  </div>
</section>
'''
    # Approach steps
    steps = [('01', 'Discover', 'We begin by understanding your home, your priorities and what you would like to change.'),
             ('02', 'Plan', 'We define the direction, consider materials and establish a clear renovation plan.'),
             ('03', 'Transform', 'The renovation takes shape through careful execution and attention to every detail.'),
             ('04', 'Reveal', 'The final details come together, creating a space that feels more beautiful, functional and personal.')]
    sh = ''.join(f'<li class="step" data-reveal style="--d:{i*80}ms"><span class="step__n">{n}</span><h3 class="headline-sm">{t}</h3><p>{d}</p></li>' for i, (n, t, d) in enumerate(steps))
    b += f'''<section class="section" id="approach" aria-labelledby="approach-title">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow eyebrow--rule">05 / From first idea to final detail</span>
      <h2 class="display-md" id="approach-title">A clear process. A considered result.</h2>
      <p>A thoughtful renovation starts with understanding what matters. Our approach keeps every stage intentional, organized and focused on the final space.</p>
    </div>
    <ol class="steps">{sh}</ol>
    <p style="margin-top:48px"><a class="text-link text-link--arrow" href="approach.html">See the full approach {icon('arrow')}</a></p>
  </div>
</section>
'''
    # Client stories
    quotes = [('01', 'From the first conversation, the entire vision felt thoughtful and clear. The finished kitchen feels more open, welcoming and beautifully suited to the way we live.', 'Kitchen Remodeling'),
              ('02', 'What was once an ordinary bathroom has become one of our favorite spaces at home. The materials, lighting and small details make such a difference.', 'Bathroom Renovation'),
              ('03', 'The transformation brought a completely different feeling to our home. Everything feels more connected, comfortable and considered.', 'Whole-Home Transformation')]
    sl = ''
    for k, (n, q, s) in enumerate(quotes):
        sl += f'''<li class="slide{' is-active' if k == 0 else ''}" role="group" aria-roledescription="slide" aria-label="{k+1} of 3">
  <figure class="slide__inner">
    <div class="slide__meta"><span class="slide__n">{n}</span><span class="badge">Sample</span></div>
    <blockquote class="slide__q">“{q}”</blockquote>
    <footer><span>Illustrative client feedback</span><span>{s}</span></footer>
  </figure>
</li>'''
    dots = ''.join(f'<button class="dot" type="button" aria-label="Go to story {k+1}"{" aria-current=\"true\"" if k == 0 else ""}></button>' for k in range(3))
    b += f'''<section class="section section--alt" id="client-stories" aria-labelledby="stories-title">
  <div class="container">
    <div class="stories__head">
      <div class="section-head" data-reveal>
        <span class="eyebrow eyebrow--rule">Client stories</span>
        <h2 class="display-md" id="stories-title">A better experience, remembered.</h2>
        <p>Every transformation is personal. Discover the experiences behind the spaces, and what it means to create a home that feels right.</p>
      </div>
      <span class="badge">Illustrative demonstration</span>
    </div>
    <div class="carousel" data-carousel role="region" aria-roledescription="carousel" aria-label="Client stories (illustrative)" data-reveal>
      <div class="carousel__viewport"><ul class="carousel__track" aria-live="polite">{sl}</ul></div>
      <div class="carousel__ui">
        <span class="carousel__count" data-count aria-hidden="true">01 / 03</span>
        <div class="carousel__dots">{dots}</div>
        <div class="carousel__nav">
          <button class="round-btn" type="button" data-prev aria-label="Previous story">{icon('chev-l')}</button>
          <button class="round-btn" type="button" data-next aria-label="Next story">{icon('chev-r')}</button>
        </div>
      </div>
    </div>
  </div>
</section>
'''
    # Studio / difference
    b += f'''<section class="section" id="studio" aria-labelledby="studio-title">
  <div class="container difference">
    <div class="difference__head" data-reveal>
      <span class="eyebrow eyebrow--rule">06 / The NOREL difference</span>
      <h2 class="display-md" id="studio-title">A better way to think about home.</h2>
      <p>We believe the best renovations are not simply about changing what you see. They are about understanding how a home works, how it feels and how it can serve you better.</p>
    </div>
    <div class="pillars" data-reveal>
      <div class="pillar"><h3>Thoughtful Design</h3><p>Every decision should have a purpose, from the overall layout to the smallest finishing detail.</p></div>
      <div class="pillar"><h3>Considered Materials</h3><p>Beautiful materials, chosen for their character, quality and ability to work together.</p></div>
      <div class="pillar"><h3>Careful Execution</h3><p>A disciplined approach to details, consistency and the overall renovation experience.</p></div>
    </div>
    <div class="swatch-block" data-reveal>
      <span class="eyebrow eyebrow--rule">Signature palette</span>
      <div class="swatches" role="list">
        <figure class="swatch" role="listitem"><div class="swatch__chip swatch__chip--limestone"></div><figcaption>Limestone</figcaption></figure>
        <figure class="swatch" role="listitem"><div class="swatch__chip swatch__chip--boucle"></div><figcaption>Bouclé</figcaption></figure>
        <figure class="swatch" role="listitem"><div class="swatch__chip swatch__chip--oak"></div><figcaption>Light Oak</figcaption></figure>
        <figure class="swatch" role="listitem"><div class="swatch__chip swatch__chip--metal"></div><figcaption>Champagne Metal</figcaption></figure>
      </div>
    </div>
  </div>
</section>
'''
    faq = [('What types of renovation projects does NOREL focus on?', 'NOREL focuses on residential transformations, including kitchen remodeling, bathroom renovation, interior updates and complete home renovations.'),
           ('Can I renovate just one room?', 'Yes. A project can focus on an individual space or cover a complete home, depending on your needs.'),
           ('How does a renovation project begin?', 'It begins with a conversation about your home, priorities and the changes you have in mind.'),
           ('Can materials and finishes be discussed during planning?', 'Yes. Material selection and finishing details are important parts of creating a coherent and comfortable home.'),
           ('What makes a thoughtful renovation different?', 'It considers both appearance and everyday functionality, ensuring the finished space feels beautiful, practical and personal.')]
    b += f'''<section class="section section--alt" id="faq" aria-labelledby="faq-title">
  <div class="container faq">
    <div class="faq__head" data-reveal>
      <span class="eyebrow eyebrow--rule">07 / Good to know</span>
      <h2 class="headline-lg" id="faq-title">A few things worth knowing.</h2>
    </div>
    <div class="accordion-wrap" data-reveal>{accordion('faq', faq, 0).replace('class="accordion"', 'class="accordion" style="grid-column:auto"')}</div>
  </div>
</section>
'''
    b += cta(pre, img('home/contact-band.webp', '', pre), 'cta--image')
    b += '</main>\n' + footer(pre, home=True) + scripts(pre, ['sliders', 'work', 'testimonials'])
    write('index.html', h + b)


# ---------------------------------------------------------------------------
# WORK
# ---------------------------------------------------------------------------
def work():
    pre = ''
    h = head(pre, 'Work — Concept Transformations | NOREL',
             'Explore eight NOREL concept transformations — kitchens, bathrooms, living spaces and whole homes — with interactive before-and-after comparisons.',
             'hero/work-hero.webp',
             extra='<link rel="preload" as="image" href="assets/images/hero/work-hero.webp">\n')
    b = header(pre, 'Work')
    b += '<main id="main">\n'
    b += f'''<section class="page-hero page-hero--split" id="work-top" aria-labelledby="work-title">
  <div class="container work-hero">
    <div class="work-hero__copy">
      <span class="eyebrow eyebrow--rule">Selected transformations</span>
      <h1 class="display-lg" id="work-title">Every home has more potential.</h1>
      <p class="lede">Explore a collection of transformations that bring new life to kitchens, bathrooms and everyday living spaces.</p>
      <div><a class="btn btn--ghost" href="#transformations">Explore the transformations {icon('arrow')}</a></div>
      <div class="work-hero__stat"><strong>08</strong><span class="label-sm muted">Concept studies · Before &amp; after</span></div>
    </div>
    <div class="work-hero__media">
      <div class="frame">{img('hero/work-hero.webp', 'A warm living room with curved cream sofas, a travertine coffee table and soft daylight through tall windows', pre, eager=True, prio=True)}</div>
    </div>
  </div>
</section>
<div class="filter-bar" id="filter-bar">
  <div class="container filter-bar__inner">
    <div class="filter-pills" role="group" aria-label="Filter transformations by category" data-filter-group data-target="#transformation-list" data-count="#filter-count">
      <button class="pill" type="button" data-filter="all" aria-pressed="true">All transformations</button>
      <button class="pill" type="button" data-filter="kitchens" aria-pressed="false">Kitchens</button>
      <button class="pill" type="button" data-filter="bathrooms" aria-pressed="false">Bathrooms</button>
      <button class="pill" type="button" data-filter="living-spaces" aria-pressed="false">Living spaces</button>
      <button class="pill" type="button" data-filter="whole-home" aria-pressed="false">Whole home</button>
    </div>
    <p class="filter-count" id="filter-count" role="status" aria-live="polite">Showing <strong>8</strong> Concept Transformations</p>
  </div>
</div>
<section id="transformations" aria-labelledby="transformations-title">
  <div class="container transformations-head" data-reveal>
    <span class="eyebrow eyebrow--rule">01 / Before &amp; after archive</span>
    <h2 class="headline-lg" id="transformations-title">Drag to compare each space.</h2>
  </div>
  <div class="container" id="transformation-list" data-assign-layout>
'''
    for p in PROJECTS:
        chips = ''.join(f'<li class="chip">{m}</li>' for m in p['mats'])
        dots = ''.join(f'<i style="--c:{c}"></i>' for c in p['pal'])
        b += f'''    <article class="transformation" id="{p['id']}" data-category="{p['cat']}" data-layout="a" aria-labelledby="{p['id']}-title">
      <div class="transformation__grid" data-reveal>
        <div class="transformation__media">
          {compare(f"projects/{p['slug']}-before.webp", f"projects/{p['slug']}-after.webp", p['before'], p['after'], p['name'].title() + ' — ' + p['catlabel'], pre)}
        </div>
        <div class="transformation__body">
          <div class="transformation__top">
            <span class="transformation__no">{p['no']}</span>
            <span class="concept-label">Concept Transformation · {p['catlabel']}</span>
          </div>
          <h3 class="transformation__title" id="{p['id']}-title">{p['name']}</h3>
          <p class="transformation__desc">{p['desc']}</p>
          <div class="transformation__mat">
            <span class="label-sm muted">Key materials</span>
            <ul class="chips">{chips}</ul>
            <div class="transformation__pal"><span class="palette-dots" aria-hidden="true">{dots}</span><span>{p['paltext']}</span></div>
          </div>
'''
        if p['id'] == 'alder-house':
            b += f'''          <div class="transformation__cta"><a class="text-link" href="projects/alder-house.html">View concept case study {icon('arrow-ur')}</a></div>
'''
        b += '''        </div>
      </div>
    </article>
'''
    b += '''    <p class="empty-note" data-empty>No transformations in this category yet.</p>
  </div>
</section>
'''
    # Details gallery
    def fig(cls, src, alt, cap_b, cap):
        return f'<figure class="{cls}" data-reveal><div class="frame frame--zoom">{img(src, alt, pre)}</div><figcaption><b>{cap_b}</b><span>{cap}</span></figcaption></figure>'
    g = ''
    g += fig('g1', 'details/haven-bedside.webp', 'A bedside lamp, navy headboard and rust linen bedding in The Haven Suite', 'Night', 'Deep navy, warm lamps and rust linen.')
    g += fig('g2', 'details/evening-living-a.webp', 'A calm living room with cream sofas, a walnut coffee table and a softly lit ceiling cove', 'Living', 'Soft cove lighting over cream seating.')
    g += fig('g3', 'details/evening-living-b.webp', 'A tall living room with walnut wall panelling, a sculptural pendant, dark seating and black-framed windows', 'Living', 'Walnut panelling under a sculptural fixture.')
    g += fig('g4', 'details/slow-armchair.webp', 'A burnt orange sofa with charcoal armchairs, a floor lamp and abstract art in The Slow House', 'Furniture', 'Burnt orange and charcoal seating.')
    g += fig('g5', 'details/solace-mirror.webp', 'Charcoal stone wall with a softly backlit mirror and matte black vanity in The Solace Bath', 'Lighting', 'Charcoal stone and amber indirect glow.')
    g += fig('g6', 'details/luma-shelving.webp', 'Forest green cabinetry with a brass pendant light and open shelving beside a window', 'Cabinetry', 'Forest green millwork and brass pendants.')
    b += f'''<section class="section section--alt" id="details" aria-labelledby="details-title">
  <div class="container">
    <div class="details-head">
      <div class="section-head" data-reveal>
        <span class="eyebrow eyebrow--rule">02 / Material &amp; architectural details</span>
        <h2 class="headline-lg" id="details-title">Moods, materials and light across the home.</h2>
        <p>From sunlit organic joinery to moody evening thresholds, every material palette is tailored to how a home feels morning through night.</p>
      </div>
    </div>
    <div class="gallery">{g}</div>
    <div class="millwork split split--reverse" data-reveal>
      <div class="split__media"><div class="frame frame--zoom frame--tall">{img('details/luma-millwork.webp', 'A tall forest green cabinet with brushed brass pulls', pre)}</div></div>
      <div class="split__body">
        <span class="eyebrow eyebrow--rule">Custom millwork study</span>
        <h3 class="headline-lg">Color and storage integrated into the architecture.</h3>
        <p>Deep forest green cabinetry, honed cream stone and brushed brass hardware turn everyday utility into memorable architectural moments.</p>
        <div><a class="text-link" href="#luma-kitchen">See The Luma Kitchen {icon('arrow')}</a></div>
      </div>
    </div>
  </div>
</section>
'''
    b += cta(pre)
    b += '</main>\n' + footer(pre) + scripts(pre, ['sliders', 'work'])
    write('work.html', h + b)


# ---------------------------------------------------------------------------
# SERVICES
# ---------------------------------------------------------------------------
def services():
    pre = ''
    h = head(pre, 'Services & Expertise — NOREL Residential Renovation Studio',
             'Kitchen remodeling, bathroom renovation and whole-home transformation from NOREL — thoughtful design, considered materials and careful execution.',
             'services/kitchen.webp')
    b = header(pre, 'Services')
    b += '<main id="main">\n'
    b += '''<section class="page-hero" id="services-top" aria-labelledby="services-title">
  <div class="container page-hero__grid">
    <div class="page-hero__copy">
      <span class="eyebrow eyebrow--rule">Services &amp; Expertise</span>
      <h1 class="display-lg" id="services-title">Spaces transformed with purpose.</h1>
      <p class="lede">From individual rooms to complete residential renovations, we create thoughtful spaces that balance beauty, comfort and everyday functionality.</p>
    </div>
  </div>
</section>
<nav class="subnav" aria-label="On this page"><div class="container"><ul class="subnav__list">
  <li><a href="#kitchen-remodeling">01 — Kitchen Remodeling</a></li>
  <li><a href="#bathroom-renovation">02 — Bathroom Renovation</a></li>
  <li><a href="#whole-home">03 — Whole-Home Transformation</a></li>
  <li><a href="#material-direction">04 — Material Direction</a></li>
</ul></div></nav>
'''
    def caps(items):
        return '<div class="capabilities">' + ''.join(f'<div class="capability"><h3>{t}</h3><p>{d}</p></div>' for t, d in items) + '</div>'

    kitchen = [('Layout &amp; Circulation', 'Reworking work triangles, island proportions, and sightlines into adjacent dining or living rooms.'),
               ('Custom Cabinetry', 'Flush millwork, concealed appliance panels, and selective light oak open shelving.'),
               ('Stone &amp; Surfaces', 'Honed travertine, limestone, and subtle marble slabs with durable, tactile edge profiles.'),
               ('Layered Lighting', 'Warm under-cabinet task lighting paired with sculptural opal-glass or brushed metal pendants.')]
    bath = [('Wet-Zone Planning', 'Frameless glass enclosures, recessed shower niches, and balanced soaking tub placement.'),
            ('Custom Vanities', 'Floating fluted oak cabinetry with integrated stone basins and discreet drawer organization.'),
            ('Natural Stonework', 'Slip-conscious honed limestone and travertine surfaces sealed for long-term everyday use.'),
            ('Ambient Glow', 'Warm perimeter mirror backlighting and brushed metal fixtures that soften the room.')]
    whole = [('Spatial Continuity', 'Opening thresholds and balancing room proportions for natural daylight and effortless flow.'),
             ('Ceiling &amp; Light Cove', 'Architectural ceiling coves and dimmable ambient illumination without visual clutter.'),
             ('Plaster &amp; Flooring', 'Consistent wide-plank light oak flooring and mineral-textured walls throughout.'),
             ('Living Comfort', 'Curved bouclé upholstery, linen drapery, and sculptural furniture integrated from day one.')]

    b += f'''<section class="service-block" id="kitchen-remodeling" aria-labelledby="k-title"><div class="container"><div class="split" data-reveal>
  <div class="split__media"><div class="frame frame--zoom">{img('services/kitchen.webp', 'A bright renovated kitchen with light oak cabinetry, a pale stone island with bar stools and black-framed windows', pre)}</div></div>
  <div class="split__body">
    <span class="eyebrow eyebrow--rule">01 — Kitchen Remodeling</span>
    <h2 class="headline-lg" id="k-title">Made for everyday moments.</h2>
    <p class="intro">A place where functionality meets timeless design. We transform kitchens into calm, welcoming spaces shaped around how you cook, gather, and move through the day.</p>
    {caps(kitchen)}
    <div><a class="text-link text-link--arrow" href="work.html#alder-house">Explore The Alder House {icon('arrow')}</a></div>
  </div>
</div></div></section>
<section class="service-block" id="bathroom-renovation" aria-labelledby="b-title"><div class="container"><div class="split split--reverse" data-reveal>
  <div class="split__media split__media--tall"><div class="frame frame--zoom">{img('services/bathroom.webp', 'A renovated bathroom with a freestanding tub, a light oak vanity and a softly lit rounded mirror beside a tall window', pre)}</div></div>
  <div class="split__body">
    <span class="eyebrow eyebrow--rule">02 — Bathroom Renovation</span>
    <h2 class="headline-lg" id="b-title">Calm and refinement in daily rituals.</h2>
    <p class="intro">Thoughtfully designed bathrooms that bring quiet comfort into your morning and evening routines—combining natural stone, custom vanities, and soft indirect illumination.</p>
    {caps(bath)}
    <div><a class="text-link text-link--arrow" href="work.html#stillwater-bath">Explore The Stillwater Bath {icon('arrow')}</a></div>
  </div>
</div></div></section>
<section class="service-block" id="whole-home" aria-labelledby="w-title"><div class="container"><div class="split" data-reveal>
  <div class="split__media"><div class="frame frame--zoom">{img('services/whole-home.webp', 'An open-plan living and dining space with a curved cream sofa, black-framed windows and warm oak flooring', pre)}</div></div>
  <div class="split__body">
    <span class="eyebrow eyebrow--rule">03 — Whole-Home Transformation</span>
    <h2 class="headline-lg" id="w-title">Harmony across every room.</h2>
    <p class="intro">A complete approach to reimagining your home—aligning proportions, flooring, lighting, and natural materials so every room feels connected and comfortable to live in.</p>
    {caps(whole)}
    <div><a class="text-link text-link--arrow" href="work.html#oakline-residence">Explore The Oakline Residence {icon('arrow')}</a></div>
  </div>
</div></div></section>
<section class="section section--alt material-direction" id="material-direction" aria-labelledby="m-title"><div class="container"><div class="split split--reverse" data-reveal>
  <div class="split__media"><div class="frame frame--zoom">{img('services/material-direction.webp', 'Stone, tile and wood material samples arranged on a table beside architectural drawings', pre)}</div></div>
  <div class="split__body">
    <span class="eyebrow eyebrow--rule">04 — Material Direction</span>
    <h2 class="headline-lg" id="m-title">Every finish considered before work begins.</h2>
    <p class="intro">Material selection is never an afterthought. We curate stone, plaster, wood, textiles, and metal finishes together so the finished home feels cohesive and enduring.</p>
    <div><a class="text-link text-link--arrow" href="approach.html#stage-02">See how we plan {icon('arrow')}</a></div>
  </div>
</div></div></section>
'''
    qs = [('Can I start with a single room such as a kitchen or bathroom?', 'Yes. Many homeowners begin with a focused kitchen remodel or bathroom renovation, while others engage us for a complete residential transformation.'),
          ('Are materials and finishes selected during planning?', 'Yes. Stone, cabinetry, plaster, textiles, and hardware are reviewed together early in planning so every element works harmoniously.'),
          ('How does NOREL approach residential projects?', 'Every project follows four clear stages—Discover, Plan, Transform, and Reveal—keeping priorities, materials, and execution aligned from start to finish.')]
    b += f'''<section class="section" id="service-questions" aria-labelledby="sq-title"><div class="container questions">
  <div class="questions__head" data-reveal><span class="eyebrow eyebrow--rule">Service questions</span><h2 class="headline-lg" id="sq-title">How we work with you.</h2></div>
  <div class="accordion-wrap" data-reveal>{accordion('sq', qs, 0).replace('class="accordion"', 'class="accordion" style="grid-column:auto"')}</div>
</div></section>
'''
    b += cta(pre)
    b += '</main>\n' + footer(pre) + scripts(pre, [])
    write('services.html', h + b)


# ---------------------------------------------------------------------------
# APPROACH
# ---------------------------------------------------------------------------
def approach():
    pre = ''
    h = head(pre, 'Our Approach — NOREL Residential Renovation Studio',
             'NOREL’s four-stage renovation approach: Discover, Plan, Transform and Reveal — from first idea to final detail.',
             'approach/stage-04-reveal.webp')
    b = header(pre, 'Approach')
    b += '<main id="main">\n'
    b += '''<section class="page-hero" id="approach-top" aria-labelledby="approach-title">
  <div class="container page-hero__grid">
    <div class="page-hero__copy">
      <span class="eyebrow eyebrow--rule">From first idea to final detail</span>
      <h1 class="display-lg" id="approach-title">A clear process. A considered result.</h1>
      <p class="lede">A thoughtful renovation starts with understanding what matters. Our approach keeps every stage intentional, organized and focused on the final space.</p>
    </div>
  </div>
</section>
<nav class="subnav" aria-label="Stages"><div class="container"><ul class="subnav__list">
  <li><a href="#stage-01">01 — Discover</a></li>
  <li><a href="#stage-02">02 — Plan</a></li>
  <li><a href="#stage-03">03 — Transform</a></li>
  <li><a href="#stage-04">04 — Reveal</a></li>
  <li><a href="#principles">Principles</a></li>
</ul></div></nav>
'''
    def checks(items):
        return '<ul class="checklist">' + ''.join(f'<li><span>{t}</span><span>{n}</span></li>' for t, n in items) + '</ul>'
    stages = [
        ('01', 'Discover', 'We begin by understanding your home, your priorities and what you would like to change.',
         'Before drawing a single line, we study how natural light moves through the rooms and how your household uses each space every day.',
         [('Understanding daily routines &amp; spatial priorities', '01.1'), ('Reviewing existing proportions, circulation &amp; daylight', '01.2'), ('Defining project scope—single room or whole home', '01.3')],
         'approach/stage-01-discover.webp', 'An existing living room with a brick fireplace, parquet flooring and tall windows, photographed to study light and proportions', False, ''),
        ('02', 'Plan', 'We define the direction, consider materials and establish a clear renovation plan.',
         'Stone, plaster, light oak, textiles, and fixtures are curated together so every surface complements the next before work begins.',
         [('Architectural layout &amp; millwork elevations', '02.1'), ('Tactile material board &amp; finish selection', '02.2'), ('Lighting, fixture &amp; detail coordination', '02.3')],
         'approach/stage-02-material-board.webp', 'A material board showing limestone, light oak and plaster samples with printed plans and a ceramic cup', True, ' frame--board'),
        ('03', 'Transform', 'The renovation takes shape through careful execution and attention to every detail.',
         'Joinery, stone installation, plastering, and lighting are sequenced with discipline so the design intent holds through every corner.',
         [('Coordinated site execution &amp; sequencing', '03.1'), ('Precision stone, millwork &amp; plaster craft', '03.2')],
         'approach/stage-03-transform.webp', 'A kitchen mid-renovation: new oak cabinetry and a stone island being installed while a tradesperson works', False, ''),
        ('04', 'Reveal', 'The final details come together, creating a space that feels more beautiful, functional and personal.',
         'Hardware, lighting calibration, textiles, and finishing touches are reviewed room by room so your home is ready to live in from day one.',
         [], 'approach/stage-04-reveal.webp', 'A finished living room with a fireplace, a curved cream sofa, warm timber details and tall windows', True, ''),
    ]
    for n, t, lead, intro, items, src, alt, rev, fcls in stages:
        extra = checks(items) if items else ''
        b += f'''<section class="stage" id="stage-{n}" aria-labelledby="s{n}-title"><div class="container"><div class="stage__grid{' stage--reverse' if rev else ''}" data-reveal>
  <div class="stage__media"><div class="frame frame--zoom{fcls}">{img(src, alt, pre)}</div></div>
  <div class="stage__body">
    <div class="stage__label"><span class="stage__big" aria-hidden="true">{n}</span><span class="eyebrow">Stage {n}</span></div>
    <h2 class="headline-lg" id="s{n}-title">{t}</h2>
    <p class="body-lg">{lead}</p>
    <p class="intro muted">{intro}</p>
    {extra}
  </div>
</div></div></section>
'''
    b += f'''<section class="section section--alt" id="principles" aria-labelledby="pr-title"><div class="container">
  <div class="split" data-reveal>
    <div class="split__media"><div class="frame frame--zoom frame--square">{img('approach/principles.webp', 'A built-in oak bench and shelving alcove with concealed warm lighting against a limestone plaster wall', pre)}</div></div>
    <div class="split__body">
      <span class="eyebrow eyebrow--rule">The NOREL difference</span>
      <h2 class="headline-lg" id="pr-title">A better way to think about home.</h2>
      <p>We believe the best renovations are not simply about changing what you see. They are about understanding how a home works, how it feels and how it can serve you better.</p>
      <div class="capabilities" style="grid-template-columns:1fr">
        <div class="capability"><h3>Thoughtful Design</h3><p>Every decision should have a purpose, from the overall layout to the smallest finishing detail.</p></div>
        <div class="capability"><h3>Considered Materials</h3><p>Beautiful materials, chosen for their character, quality and ability to work together.</p></div>
        <div class="capability"><h3>Careful Execution</h3><p>A disciplined approach to details, consistency and the overall renovation experience.</p></div>
      </div>
      <div class="btn-row"><a class="btn btn--ghost" href="work.html">See the work {icon('arrow')}</a></div>
    </div>
  </div>
</div></section>
'''
    b += cta(pre)
    b += '</main>\n' + footer(pre) + scripts(pre, [])
    write('approach.html', h + b)


# ---------------------------------------------------------------------------
# ALDER HOUSE PROJECT PAGE
# ---------------------------------------------------------------------------
def alder():
    pre = '../'
    h = head(pre, 'THE ALDER HOUSE — NOREL Concept Project',
             'The Alder House: a concept kitchen remodel with matte black cabinetry, an ivory plaster hood and a natural stone island. A NOREL concept project.',
             'projects/alder-detail-main.webp')
    b = header(pre, 'Work')
    b += '<main id="main">\n'
    others = [('stillwater-bath', 'The Stillwater Bath'), ('oakline-residence', 'The Oakline Residence'), ('slow-house', 'The Slow House')]
    sw = '<a class="pill" href="../work.html#alder-house" aria-current="page">The Alder House</a>' + ''.join(f'<a class="pill" href="../work.html#{i}">{n}</a>' for i, n in others)
    b += f'''<section class="project-top"><div class="container">
  <div class="project-top__row">
    <a class="back-link" href="../work.html#alder-house">{icon('arrow')} Back to Work &amp; Transformations</a>
    <div class="project-switch" role="navigation" aria-label="Concept portfolio archive">{sw}</div>
  </div>
  <div class="project-title" data-reveal>
    <div class="project-title__main">
      <span class="concept-label">Concept Project · Kitchen Remodeling</span>
      <h1 class="display-lg">THE ALDER HOUSE</h1>
      <p class="headline-sm" style="font-style:italic">Contemporary warmth.</p>
      <p>An enclosed, dated kitchen reimagined in crisp daylight. Matte black cabinetry, an ivory plaster hood and a thick natural stone island with softly radiused corners balance bold architectural contrast with everyday warmth.</p>
    </div>
    <dl class="facts">
      <div><dt>Category</dt><dd>Kitchen Remodeling</dd></div>
      <div><dt>Status</dt><dd>Concept Study</dd></div>
      <div><dt>Focus</dt><dd>Flow, Stone &amp; Soft Light</dd></div>
      <div><dt>Palette</dt><dd>Black, Ivory, Natural Stone</dd></div>
    </dl>
  </div>
</div></section>
'''
    views = [('projects/alder-detail-main.webp', 'The Alder House kitchen: matte black cabinetry, a stone island with cream stools and brass pendant lights in daylight', 'Primary view', 'Matte black cabinetry wraps a thick stone island with cream counter stools.'),
             ('projects/alder-detail-island.webp', 'The stone island of The Alder House with softly radiused corners, cream curved stools and brass pendants above', 'Stone island', 'A softly radiused stone island with curved cream seating.'),
             ('projects/alder-detail-cabinetry.webp', 'Matte black upper and lower cabinetry with a dark stone backsplash and brass pulls in The Alder House', 'Cabinetry', 'Flush matte black millwork with a dark stone backsplash.'),
             ('projects/alder-detail-lighting.webp', 'Two brass pendant lights hanging above The Alder House island with a bright window beyond', 'Pendant lighting', 'Brass pendants and a bright window balance the dark cabinetry.')]
    thumbs = ''
    for k, (src, alt, lab, cap) in enumerate(views):
        w, hh = dims(src)
        thumbs += f'''<button class="thumb" type="button" aria-pressed="{'true' if k == 0 else 'false'}" data-src="{pre}assets/images/{src}" data-alt="{html.escape(alt, quote=True)}" data-caption="{html.escape(cap, quote=True)}" data-w="{w}" data-h="{hh}">
  <div class="frame">{img(src, lab + ' thumbnail', pre, eager=(k < 1))}</div><span>{k+1:02d} — {lab}</span></button>'''
    w0, h0 = dims(views[0][0])
    b += f'''<section class="section" style="padding-top:0" aria-label="Project gallery"><div class="container">
  <div class="project-gallery" data-project-gallery>
    <div class="project-gallery__main"><div class="frame"><img data-gallery-main src="{pre}assets/images/{views[0][0]}" alt="{html.escape(views[0][1], quote=True)}" width="{w0}" height="{h0}" fetchpriority="high"></div></div>
    <div class="project-gallery__cap"><span data-gallery-caption>{views[0][3]}</span><span class="label-sm muted" data-gallery-index aria-hidden="true">01 / 04</span></div>
    <div class="thumbs" role="group" aria-label="Choose a view">{thumbs}</div>
  </div>
</div></section>
'''
    mats = [('Stone &amp; Surfaces', 'Natural Stone Island &amp; Counters', 'Thick island slab with radiused edges and a continuous honed counter, selected for how it catches natural daylight.', '#BDB5A8'),
            ('Millwork', 'Matte Black Cabinetry', 'Flush, low-sheen black millwork that anchors the room and lets the stone and plaster read as lighter.', '#1b1b1a'),
            ('Walls &amp; Hood', 'Ivory Plaster', 'A matte, hand-troweled ivory finish across the hood and surrounding walls for soft light diffusion.', '#F1ECDF'),
            ('Upholstery', 'Ivory Bouclé Stools', 'Curved, tactile seating that softens the architectural lines at the island.', '#E8E1D0'),
            ('Hardware &amp; Lighting', 'Warm Brass', 'Low-sheen pulls, faucet and pendant fixtures that add a quiet warm metallic accent.', '#B08D4A')]
    ml = ''.join(f'<div class="material"><span class="material__sw" style="--c:{c}" aria-hidden="true"></span><div><span class="label-sm">{k}</span><h3>{t}</h3><p>{d}</p></div></div>' for k, t, d, c in mats)
    b += f'''<section class="section section--alt" id="materials" aria-labelledby="mat-title"><div class="container materials">
  <div class="materials__head" data-reveal>
    <span class="eyebrow eyebrow--rule">Materials breakdown</span>
    <h2 class="headline-lg" id="mat-title">Considered materials, chosen to live together.</h2>
    <p>Every surface is selected for how it ages, catches natural daylight, and feels under hand—keeping the palette restrained and the contrast deliberate.</p>
    <div class="frame frame--zoom frame--inset">{img('projects/alder-detail-stone.webp', 'A dark honed stone counter with an undermount sink, a brass faucet and a tall utensil crock', pre)}</div>
  </div>
  <div class="materials__list" data-reveal>{ml}</div>
</div></section>
'''
    b += f'''<section class="section" aria-label="Continue exploring"><div class="container" style="display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;align-items:center">
  <a class="btn btn--ghost" href="../work.html#alder-house">{icon('arrow')} Back to the Alder House comparison</a>
  <a class="text-link text-link--arrow" href="../work.html#stillwater-bath">Next: The Stillwater Bath {icon('arrow')}</a>
</div></section>
'''
    b += cta(pre)
    b += '</main>\n' + footer(pre) + scripts(pre, ['gallery'])
    write('projects/alder-house.html', h + b)


home(); work(); services(); approach(); alder()
print('built')
