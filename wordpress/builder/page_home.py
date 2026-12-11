"""Homepage: the approved time-of-day design, split into Elementor sections."""
from el import C, H, T, X, S
from parts import *

SKY = '''<div class="sky" aria-hidden="true">
<svg class="sky-svg" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice"><defs>
<radialGradient id="glow"><stop offset="0" stop-color="var(--sky-glow)" stop-opacity=".9"/><stop offset="1" stop-color="var(--sky-glow)" stop-opacity="0"/></radialGradient>
<mask id="cres"><rect width="1440" height="900" fill="#fff"/><circle id="mcut" r="22" fill="#000"/></mask></defs>
<g id="stars"></g><circle id="halo" r="260" fill="url(#glow)"/><circle id="sunc" r="34"/><circle id="moon" r="24" mask="url(#cres)"/></svg>
<svg class="city" viewBox="0 0 1440 320" preserveAspectRatio="xMidYMax slice"><g id="far"></g><g id="near"></g></svg>
</div>'''

BLUEPRINT = '''<div class="blueprint" aria-label="Our four engagement models, connected to one Salesforce core">
<div class="bp-bar"><span class="dots"><i></i><i></i><i></i></span><span class="bp-title">Simpliigence By Design</span><span class="bp-live">Architecture-first</span></div>
<div class="bp-body">
<svg class="wires" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true">
<path d="M150 70 H330 C390 70 400 150 500 150" pathLength="100"/><path d="M150 230 H330 C390 230 400 150 500 150" pathLength="100"/>
<path d="M850 70 H670 C610 70 600 150 500 150" pathLength="100"/><path d="M850 230 H670 C610 230 600 150 500 150" pathLength="100"/>
<path class="pulse" d="M150 70 H330 C390 70 400 150 500 150" pathLength="100"/><path class="pulse p2" d="M850 230 H670 C610 230 600 150 500 150" pathLength="100"/>
<path class="pulse p3" d="M850 70 H670 C610 70 600 150 500 150" pathLength="100"/><path class="pulse p4" d="M150 230 H330 C390 230 400 150 500 150" pathLength="100"/></svg>
<a class="mod m1" href="/expertise/enterprise-by-design/"><span class="mi">ICglobe</span><b>Enterprise By Design</b></a>
<a class="mod m2" href="/expertise/concierge-by-design/"><span class="mi">ICheadset</span><b>Concierge By Design</b></a>
<div class="core"><svg class="core-cloud" aria-hidden="true"><use href="#i-cloudfill"/></svg></div>
<a class="mod m3" href="/expertise/salesforce-by-design/"><span class="mi">ICcloud</span><b>Salesforce By Design</b></a>
<a class="mod m4" href="/expertise/placement-by-design/"><span class="mi">ICusers</span><b>Placement By Design</b></a>
</div>
<ol class="bp-steps" aria-label="The rhythm of delivery">
<li class="done"><span>01</span>Initial planning</li><li class="done"><span>02</span>Solution design</li>
<li class="now"><span>03</span>Implementation</li><li><span>04</span>Long-term evolution</li></ol>
</div>
<div class="teams-wrap"><div class="teams-head"><span class="eyebrow">Follow-the-sun delivery</span><span id="teams-live" class="teams-live"></span></div><div class="teams" id="teams" aria-live="off"></div></div>'''
for n in ('globe', 'headset', 'cloud', 'users'):
    BLUEPRINT = BLUEPRINT.replace('IC' + n, ic(n))

SVC = [
    ('globe', 'Enterprise By Design', 'Go to market faster and manage enterprise complexity with Salesforce implementation services designed for faster turnaround, global scale, and sustained performance. Complementary to your own teams managing Salesforce integration services and Salesforce ERP integration across regions and functions.', '/expertise/enterprise-by-design/'),
    ('headset', 'Concierge By Design', 'Enhance your CRM without overextending your team or compromising quality. Our Salesforce managed services cover strategic planning, system optimization, reporting, and day-to-day operations – end to end.', '/expertise/concierge-by-design/'),
    ('users', 'Placement By Design', 'Access talent exactly when and how you need it, with professionals who understand both technology and your business context. Certified talent deployed with precision. Embedded, fractional, or full-delivery to support mission-critical initiatives.', '/expertise/placement-by-design/'),
    ('cloud', 'Salesforce By Design', 'Transform your business with our Salesforce implementation services and architecture expertise that evolves with your ambitions. A trusted Salesforce implementation partner that designs for speed and focus — backed by end-to-end Salesforce integration services capabilities.', '/expertise/salesforce-by-design/'),
]
svc_html = '<div class="sv-list">' + ''.join(
    f'<article class="svc"><div class="svc-top"><span class="mi">{ic(i)}</span><span class="num">{n + 1:02d}</span></div>'
    f'<h3><a href="{u}">{t}</a></h3><p>{d}</p><a class="link" href="{u}" aria-hidden="true" tabindex="-1">Learn MORE about {t} {ic("arrow")}</a></article>'
    for n, (i, t, d, u) in enumerate(SVC)) + '</div>'

HOME_LOGOS = [('Sumedco-Logo-3f2553f5', 'Sumedco', 190, 160), ('SMS-MAGIC-logo-c446720d', 'SMS-Magic', 512, 88),
              ('Integrity-Logo-274265f8', 'Integrity', 182, 160), ('DomiKnow-Logo-fbda7c50', 'dominKnow', 513, 107),
              ('Above_all_logo-1a8e76d7', 'Above All', 513, 98), ('Clarasys-logo-97112f0e', 'Clarasys', 476, 89),
              ('Ultimate-Ventures-Logo-979dc561', 'Ultimate Ventures', 363, 160)]
_lg = lambda hidden: ''.join(f'<img src="{PLUG}/clients/{f}.webp" alt="{"" if hidden else a}" width="{w}" height="{h}" loading="lazy">' for f, a, w, h in HOME_LOGOS)
track, track2 = _lg(False), _lg(True)
marquee = f'<div class="marquee"><div class="m-track">{track}</div><div class="m-track" aria-hidden="true">{track2}</div></div>'

BENTO = f'''<div class="bento">
<article class="tile t-big"><span class="mi">{ic("layers")}</span><div><h3>Cross-industry delivery</h3><p class="seg"><span>Enterprises</span><span>Growth Business</span><span>Small &amp; Medium</span></p></div></article>
<article class="tile"><span class="mi">{ic("badge")}</span><div><h3>Certified teams</h3><p>Across major platforms &amp; Salesforce ecosystems</p></div></article>
<article class="tile"><span class="mi">{ic("target")}</span><div><h3>Outcome focused</h3><p>Speed, adoption, and sustained value</p></div></article>
<article class="tile t-wide"><span class="mi">{ic("globe")}</span><div><h3>Global delivery model</h3><p class="big-num">24x7x365 <small>support</small></p></div></article>
</div>'''

RHYTHM = '<ol class="rhythm">' + ''.join(f'<li><span class="r-num">{i:02d}</span><span class="r-name">{t}</span></li>' for i, t in enumerate(['Initial planning', 'Solution design', 'Implementation', 'Long-term evolution'], 1)) + '</ol>'

HOME_FAQ = [
    ('What does Simpliigence do?', 'Simpliigence is an architecture-first accredited Salesforce consulting partner. We help high-growth companies design, implement, and manage scalable Salesforce solutions, with integration, automation, and AI built in from day one.'),
    ('Which Salesforce services does Simpliigence offer?', 'Four engagement models: <a href="/expertise/enterprise-by-design/">Enterprise By Design</a> for enterprise Salesforce consulting, <a href="/expertise/concierge-by-design/">Concierge By Design</a> for Salesforce managed services, <a href="/expertise/salesforce-by-design/">Salesforce By Design</a> for full-lifecycle implementation, and <a href="/expertise/placement-by-design/">Placement By Design</a> for certified talent.'),
    ('Is Simpliigence a Salesforce partner?', 'Yes. Simpliigence is a Salesforce Accredited Partner, accredited in Sales, Agentforce Services, and Small Business.'),
    ('Where are Simpliigence teams located?', 'Our teams work across the US, Canada, and India, with a global delivery model that provides 24x7x365 support.'),
    ('How do I get started?', 'Book a 20-minute conversation with a <a href="/talk-to-a-solution-architect/">Salesforce Solution Architect</a>, call +1 (973) 218-4840 (USA) or +1 (548) 325-8910 (CA), or email bydesign@simpliigence.com.'),
]


def build():
    return [
        C('hero sunhero',
          C('sky-zone',
            X(SKY, 'Sky scene (time of day)'),
            C('wrap hero-in',
              X('<p class="greet" id="greet" aria-live="polite">Good day.</p>', 'Greeting'),
              X('<p class="pill"><span class="pill-dot"></span>Architecture-First Accredited Salesforce Consulting Partner</p>', 'Badge'),
              H('Partners in Innovation, Delivering Outcomes That Matter, <em>By Design</em>', 'h1'),
              T('<p class="lede">We help high-growth companies design, implement, and manage scalable Salesforce solutions, with integration, automation, and AI built in from day one.</p>'),
              X('<div class="ctas">' + btn('Talk to a Solution Architect', CONTACT) + btn('All Services', '/expertise/', 'ghost', 'lg', False) + '</div>', 'Buttons'))),
          C('wrap bp-wrap', X(BLUEPRINT, 'Blueprint + office times')), tag='section', title='Hero'),

        C('sec statement', C('wrap st-in',
            H('Our Customers Define Us', 'h2', 'eyebrow tx'),
            T('<p class="st-text"><strong>Global Enterprises and Local Innovators</strong> who prioritize and invest in innovation partner with us to deliver on both <strong>strategic priorities</strong> and <strong>day-to-day operations.</strong></p>')),
          tag='section', title='Our Customers Define Us'),

        C('sec services', C('wrap sv-in',
            C('sv-head',
              H('Expertise', 'p', 'eyebrow tx'),
              H('Salesforce Services, <em>By Design</em>', 'h2'),
              T('<p>As a leading Salesforce consulting partner, we deliver Salesforce consulting services and Salesforce implementation services through engagement models that reflect how real businesses evolve and scale.</p>'),
              X(btn('All Services', '/expertise/', 'ghost', 'md'), 'Button')),
            X(svc_html, 'Service cards')), tag='section', title='Salesforce Services'),

        C('clients', C('wrap cl-in', H('Our Valued Clients', 'h2', 'cl-h tx'), X(marquee, 'Client logos')), tag='section', title='Our Valued Clients'),

        C('sec bydesign', C('wrap',
            C('bd-top',
              C('bd-copy', H('Simpliigence By Design', 'p', 'eyebrow tx'), H('We believe innovation is most powerful when it’s <em>intentional.</em>', 'h2')),
              T('<p class="bd-text">Each engagement is tailored to reflect the rhythm of delivery. From initial planning, solution design, implementation, to long-term evolution.</p>')),
            H('The rhythm of delivery', 'p', 'bd-label tx'),
            X(RHYTHM, 'Delivery rhythm')), tag='section', title='Simpliigence By Design'),

        C('sec expertise', C('wrap',
            sec_head('Deep Expertise', 'Driving the Salesforce Economy', None, btn('About Simpliigence', '/about-simpliigence/', 'ghost', 'md')),
            X(BENTO, 'Expertise tiles')), tag='section', title='Deep Expertise'),

        C('sec insights', C('wrap',
            sec_head('All Insights', 'Clarity begins with the right questions. The most forward-looking organizations design and adopt.', None, btn('All Insights', '/insights/', 'ghost', 'md'), 'h2-sm'),
            X('<div class="topics" role="group" aria-label="Topics"><button type="button" aria-pressed="true">Finding strategic talent.</button><button type="button" aria-pressed="false">Designing for value at enterprise Scale.</button><button type="button" aria-pressed="false">Structuring the Salesforce platform for adoption and insight.</button></div>', 'Topics'),
            S('[sbd_insights layout="feature" count="5"]')), tag='section', title='Insights'),

        faq(HOME_FAQ, 'Salesforce Consulting, Answered', 'FAQ'),
        cta_band('Partners in Innovation, Delivering Outcomes That Matter, By Design'),
    ]
