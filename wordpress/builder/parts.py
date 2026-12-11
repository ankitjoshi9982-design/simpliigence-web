"""Reusable sections shared by several pages."""
from el import C, H, T, X, S, FAQ

PLUG = '/wp-content/plugins/simpliigence-by-design/assets/img'
UP = '/wp-content/uploads'
CONTACT = '/talk-to-a-solution-architect/'

SERVICES = [
    ('Enterprise By Design', '/expertise/enterprise-by-design/', 'globe'),
    ('Concierge By Design', '/expertise/concierge-by-design/', 'headset'),
    ('Salesforce By Design', '/expertise/salesforce-by-design/', 'cloud'),
    ('Placement By Design', '/expertise/placement-by-design/', 'users'),
]


def ic(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def btn(label, href, kind='primary', size='lg', arrow=True, extra=''):
    a = ' ' + ic('arrow') if arrow else ''
    return f'<a class="btn btn-{kind} btn-{size}" href="{href}"{extra}>{label}{a}</a>'


def crumbs(items):
    li = ''.join(f'<li><a href="{h}">{t}</a></li>' if h else f'<li><span aria-current="page">{t}</span></li>' for t, h in items)
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{li}</ol></nav>'


def ul(items, cls='checks'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{ic("check")}<span>{i}</span></li>' for i in items) + '</ul>'


def page_hero(crumb, eyebrow, h1, lede=None, more=None, ctas=None, chips=None, aside=None, cls='', after=None):
    """Interior page hero. The sky tint follows the same sun as the homepage."""
    kids = [X(crumbs(crumb), 'Breadcrumbs')]
    if eyebrow:
        kids.append(H(eyebrow, 'p', 'eyebrow tx'))
    kids.append(H(h1, 'h1', 'ph-h1'))
    if lede:
        kids.append(T(f'<p>{lede}</p>', 'ph-lede'))
    if more:
        kids.append(T(''.join(f'<p>{m}</p>' for m in more), 'ph-more'))
    if after:
        kids.append(X(after, 'Details'))
    if ctas:
        kids.append(X('<div class="ctas">' + ''.join(ctas) + '</div>', 'Buttons'))
    if chips:
        cur = chips
        links = ''.join(f'<a href="{h}"{" aria-current=page" if t == cur else ""}>{ic(i)}{t}</a>' for t, h, i in SERVICES)
        kids.append(X(f'<nav class="svc-chips" aria-label="By Design services">{links}</nav>', 'Service links'))
    body = C('ph-copy', *kids)
    inner = C('wrap ph-in' + (' ph-split' if aside else ''), body, aside) if aside else C('wrap ph-in', *kids)
    return C('phero ' + cls, X('<div class="ph-sky" aria-hidden="true"><span class="ph-glow"></span></div>', 'Sky'), inner, tag='section', title='Hero')


def sec_head(eyebrow=None, h2=None, intro=None, side=None, cls=''):
    kids = []
    if eyebrow:
        kids.append(H(eyebrow, 'p', 'eyebrow tx'))
    if h2:
        kids.append(H(h2, 'h2'))
    if intro:
        kids.append(T(f'<p>{intro}</p>', 'sec-intro'))
    head = C('sh-copy', *kids)
    return C('sec-head ' + cls, head, X(side, 'Link') if side else None)


def cta_band(h2='Build What Matters, By Design.', label='Talk to a Solution Architect', href=CONTACT):
    return C('sec cta-sec', C('wrap', C('cta',
        X(f'<svg class="cta-cloud" aria-hidden="true"><use href="#i-cloudfill"/></svg>', 'Cloud'),
        H(h2, 'h2'),
        X(btn(label, href, 'gold'), 'Button'))), tag='section', title='Call to action')


def articles(h2='Browse Our Articles'):
    return C('sec ins-strip', C('wrap',
        sec_head(None, h2, None, btn('All Insights', '/insights/', 'ghost', 'md')),
        S('[sbd_insights layout="cards" count="3"]')), tag='section', title='Articles')


def faq(items, h2='Frequently Asked Questions', eyebrow='FAQ', intro=None):
    return C('sec faq', C('wrap faq-in',
        C('faq-head', H(eyebrow, 'p', 'eyebrow tx'), H(h2, 'h2'), T(f'<p>{intro}</p>', 'sec-intro') if intro else None,
          X(btn('Talk to a Solution Architect', CONTACT, 'ghost', 'md'), 'Button')),
        FAQ(items)), tag='section', title='FAQ')


def steps(items, h2='How it Works', eyebrow=None):
    li = ''.join(f'<li><span class="st-n">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items))
    return C('sec steps-sec', C('wrap',
        sec_head(eyebrow, h2),
        X(f'<ol class="steps">{li}</ol>', 'Steps')), tag='section', title=h2)


DEFAULT_STEPS = [('Health Check', 'Digital audit of your platform'), ('Onboarding', 'Dedicated account manager + delivery team'),
                 ('Kick-Off', 'Stabilize and capture quick wins'), ('Ongoing Support', 'Continuous fixes, upgrades &amp; advice'),
                 ('Simple Billing', 'Clear reporting and monthly invoicing')]


def cards(items, cols=3, cls='cards', numbered=False):
    out = ''
    for i, it in enumerate(items):
        t, d = it[0], it[1]
        icon = it[2] if len(it) > 2 and it[2] else None
        top = f'<span class="mi">{ic(icon)}</span>' if icon else (f'<span class="num">{i + 1:02d}</span>' if numbered else '')
        out += f'<article class="card">{top}<h3>{t}</h3><p>{d}</p></article>'
    return X(f'<div class="{cls} cols-{cols}">{out}</div>', 'Cards')


def use_cases(items, pdf=None, pdf_title=None, h2='Use Cases'):
    sc = f'[sbd_contact_card pdf="{pdf}" pdf_title="{pdf_title}"]' if pdf else '[sbd_contact_card]'
    return C('sec usecases', C('wrap split',
        C('split-main', H(h2, 'h2'), X(ul(items, 'checks cols-2'), 'Use cases list')),
        S(sc, 'split-side')), tag='section', title=h2)


def quote(text, name, role, cls='quote'):
    initials = ''.join(w[0] for w in name.split()[:2])
    return (f'<figure class="{cls}">{ic("quote", "q-ic")}<blockquote><p>{text}</p></blockquote>'
            f'<figcaption><span class="q-av">{initials}</span><span><b>{name}</b><small>{role}</small></span></figcaption></figure>')


CLIENT_LOGOS = [
    ('Qu_Data_Centres_Logo', 'QuData'), ('Clarasys-Logo', 'Clarasys'), ('Ultimate-Ventures-Logo', 'Ultimate Ventures'),
    ('Sumedco-Logo', 'Sumedco'), ('Above_All_Logo', 'Above All Roofing & Exteriors'), ('Cool-Air-Logo', 'Cool Air'),
    ('Acuty_Analytics_logo', 'Acuity Analytics'), ('Carrier_Logo', 'Carrier'), ('Copeland_Logo', 'Copeland'),
    ('Orange-Capital-Partners-Logo', 'Orange Capital Partners'), ('Randstad_Logo', 'Randstad'), ('SnapOn_Logo', 'Snap-on'),
    ('Merkle_Logo', 'Merkle'), ('Elite-Recreational-Finance-Logo', 'Elite Recreational Finance'), ('KKR_Logo', 'KKR'),
    ('Lloyds_List_Intelligence_Logo', "Lloyd's List Intelligence"), ('ORS_Nasco_Logo', 'ORS Nasco'), ('Paprima_Logo', 'Paprima'),
    ('Pontil_Drilling_Logo', 'Pontil Drilling'), ('Protectolite_Composite_Logo', 'Protectolite Composites'),
    ('SMS_Magic_Logo', 'SMS-Magic'), ('Solarkal_Logo', 'SolarKal'), ('Whitemore_Logo', 'Whitmore'), ('Zinnia_Logo', 'Zinnia'),
    ('Integrity-Together-Logo', 'Integrity'), ('DominKnow-Logo', 'dominKnow'), ('IDFC_First_Bank_Logo', 'IDFC First Bank'),
]


import json as _json, os as _os
DIMS = _json.load(open(_os.path.join(_os.path.dirname(__file__), 'imgdims.json')))


def img(path, alt, cls='', lazy=True):
    """path is relative to /wp-content/uploads, e.g. /2026/12/KKR_Logo.webp. Real sizes keep the layout stable."""
    w, h = DIMS.get(path, (200, 80))
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{UP}{path}" alt="{alt}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""} decoding="async">'


def logo_img(f, alt, hidden=False):
    return img(f'/2026/12/{f}.webp', '' if hidden else alt)
