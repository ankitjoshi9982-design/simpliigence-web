"""Simpliigence By Design, About, Customers, Talk to a Solution Architect, Insights, Privacy Policy."""
import re
from el import C, H, T, X, S
from parts import *

HOME = ('Home', '/')


def sbd():
    offers = [('Enterprise by Design', 'Strategic transformation for complex organizations', '/expertise/enterprise-by-design/', 'globe'),
              ('Concierge by Design', 'Agile support for growing teams (Packaged + Concierge)', '/expertise/concierge-by-design/', 'headset'),
              ('Placement by Design', 'Strategic staffing + Solutions', '/expertise/placement-by-design/', 'users'),
              ('Salesforce by Design', 'Full-lifecycle services', '/expertise/salesforce-by-design/', 'cloud')]
    off_html = '<div class="cards cols-4">' + ''.join(f'<a class="card card-link" href="{h}"><span class="mi">{ic(i)}</span><h3>{t}</h3><p>{d}</p><span class="link">Read More<span class="screen-reader-text"> about {t}</span> {ic("arrow")}</span></a>' for t, d, h, i in offers) + '</div>'
    pillars = '<div class="pillars">' + ''.join(f'<article class="pillar"><span class="mi">{ic(i)}</span><h3>{t}</h3></article>' for t, i in [('Architecture First', 'layers'), ('Innovation at heart', 'bolt'), ('Scalable, simple, future-ready', 'scale')]) + '</div>'
    return [
        page_hero([HOME, ('Simpliigence By Design', None)], 'Salesforce Accredited Partner', '“By Design” is our promise',
                  'Every engagement is intentional, tailored, and built to deliver speed, direction, and results.', None, [btn('Talk to a Solution Architect', CONTACT)]),
        C('sec', C('wrap', sec_head(None, 'Our Philosophy'), X(pillars, 'Pillars')), tag='section', title='Our Philosophy'),
        C('sec bydesign', C('wrap bd-split',
            H("We believe in intentional architecture. <em>Simplicity doesn't mean sacrificing sophistication. It means choosing tools that offer power and clarity.</em>", 'h2'),
            C('bd-list', H('Our design-first mindset ensures every Salesforce build', 'h3', 'bd-label tx'),
              X(ul(['Uses configuration before code', 'Aligns with Salesforce-native capabilities', 'Minimizes friction and redundancy', 'Tailored to the dynamics of your business']), 'List'))),
          tag='section', title='Intentional architecture'),
        C('sec', C('wrap', sec_head(None, '“By Design” Offerings'), X(off_html, 'Offerings')), tag='section', title='By Design Offerings'),
        faq([
            ('What does “By Design” mean at Simpliigence?', 'It is our promise that every engagement is intentional, tailored, and built to deliver speed, direction, and results.'),
            ('What is a design-first Salesforce build?', 'A build that uses configuration before code, aligns with Salesforce-native capabilities, minimizes friction and redundancy, and is tailored to the dynamics of your business.'),
            ('Which By Design offerings are available?', 'Enterprise by Design for complex organizations, Concierge by Design for growing teams, Placement by Design for strategic staffing, and Salesforce by Design for full-lifecycle services.'),
        ]),
        cta_band(),
    ]


def about():
    stats = [('300+', 'Successful Projects', 'Delivered across 9+ industries'), ('125+', 'Clients', 'Trust us with their most critical initiatives'),
             ('125+', 'Certified Expert', 'Across the US, Canada, and India'), ('4', 'Awards', '3x Salesforce Innovation Awards, 1x Zoho Partner Award')]
    stat_html = '<div class="stats cols-4 stats-hero">' + ''.join(f'<div class="stat"><b>{v}</b><span>{l}</span><p>{d}</p></div>' for v, l, d in stats) + '</div>'
    pill = [('Architecture First', ['Scalable design foundation', 'Reduced tech sprawl', 'Business-focused technical decisions', 'Salesforce-native solutions'], 'layers'),
            ('Innovation', ['Setting you up for success tomorrow', 'Measurable business outcomes', 'Long-term partnership approach', 'Transparent processes with built-in accountability'], 'bolt'),
            ('Global Delivery', ['24/7 × 365 support across US, Canada, and India', 'Cross-timezone collaboration', 'Multi-cultural teams', 'Specialised technical expertise at every tier'], 'globe')]
    pill_html = '<div class="lists cols-3">' + ''.join(f'<article class="list-card"><span class="mi">{ic(i)}</span><h3>{t}</h3>{ul(l)}</article>' for t, l, i in pill) + '</div>'
    people = [('Raghu Seetharam', 'Founder &amp; CEO', '/2026/05/Raghu-Seetharam-Founder-CEO-.png'),
              ('Vivin Deshpande', 'Co-founder &amp; CTO', '/2026/05/Vivin-Deshpande-Co-founder-CTO.png'),
              ('Sudha R', 'Co-founder', '/2026/05/Sudha-R-Co-founder-.png'),
              ('Anupama B', 'Senior Director, Technical Architect', '/2026/05/Anupama-B-Architect-Salesforce-Projects-.jpg'),
              ('Scott Murray', 'Senior Director', '/2026/11/Scott-Murray.webp'),
              ('Manjunath Tadahal', 'Director, India Operations', '/2026/11/Manjunath-Tadahal.webp'),
              ('Ankit Kedia', 'VP Sales, Global', '/2026/12/VP-Sales-Global-Ankit-Kedia.webp')]
    team_html = '<div class="team-grid">' + ''.join(f'<article class="person" id="{re.sub("[^a-z]+", "-", n.lower())}">{img(p, n + ", " + r.replace("&amp;", "&"))}<h3>{n}</h3><p>{r}</p></article>' for n, r, p in people) + '</div>'
    acc = [('salesforce-partner', 'Salesforce Accredited Partner'), ('accredited-sales', 'Salesforce Accredited: Sales'), ('accredited-agentforce-service', 'Salesforce Accredited: Agentforce Service'), ('accredited-small-business', 'Salesforce Accredited: Small Business')]
    certs = [('sales-cloud-consultant', 'Sales Cloud Consultant'), ('service-cloud-consultant', 'Service Cloud Consultant'), ('field-service-consultant', 'Field Service Consultant'),
             ('experience-cloud-consultant', 'Experience Cloud Consultant'), ('administrator', 'Administrator'), ('platform-app-builder', 'Platform App Builder'),
             ('platform-developer-1', 'Platform Developer I'), ('platform-developer-2', 'Platform Developer II'), ('application-architect', 'Application Architect'),
             ('data-architect', 'Data Architect'), ('sharing-visibility-architect', 'Sharing and Visibility Architect'), ('identity-access-management-architect', 'Identity and Access Management Architect'),
             ('ai-associate', 'AI Associate'), ('ai-specialist', 'AI Specialist'), ('cpq-specialist', 'CPQ Specialist'),
             ('marketing-cloud-account-engagement-specialist', 'Marketing Cloud Account Engagement Specialist'), ('manufacturing-cloud-accredited', 'Manufacturing Cloud Accredited Professional'), ('platform-x', 'Platform certification')]
    b = lambda f, a: f'<li><img src="{PLUG}/certs/{f}.webp" alt="{a}" width="120" height="120" loading="lazy" decoding="async"></li>'
    cert_html = (f'<div class="certs"><div class="cert-acc"><p class="cap-h">Salesforce Accredited Partner</p><ul>{"".join(b(f, a) for f, a in acc)}</ul></div>'
                 f'<div class="cert-team"><p class="cap-h">Team Certifications</p><ul>{"".join(b(f, a) for f, a in certs)}</ul></div></div>')
    return [
        page_hero([HOME, ('About Simpliigence', None)], 'About Simpliigence', 'Architecture-First Salesforce Consulting Partner', None, None, None),
        C('stats-wrap', C('wrap', X(stat_html, 'Stats')), title='Stats'),
        C('sec', C('wrap split',
            C('split-main', H('Your Innovation Partner', 'h2'),
              T('<p>Founded in 2020, Simpliigence emerged from a simple belief:</p><blockquote class="pull">“every business deserves technology that accelerates their unique strengths, not generic solutions that create new complexities.”</blockquote>'
                "<p>Today, we're an architecture-first Salesforce consulting partner, accredited in Sales, Agentforce Services, and Small Business, prioritizing top-tier technology investments.</p>"
                '<p>From growth-stage companies scaling rapidly to global enterprises managing complex transformations, our clients choose us because we architect solutions tailored to their unique operating needs.</p>', 'prose-sm')),
            X(f'<figure class="about-badge"><img src="{PLUG}/certs/salesforce-partner.webp" alt="Salesforce Accredited Partner" width="240" height="240" loading="lazy"><figcaption>Accredited in Sales, Agentforce Services, and Small Business</figcaption></figure>', 'Badge', 'split-side')),
          tag='section', title='Your Innovation Partner'),
        C('sec sec-alt', C('wrap', sec_head(None, 'How we work'), X(pill_html, 'Pillars')), tag='section', title='How we work'),
        C('sec', C('wrap', sec_head('Leadership', 'The team behind Simpliigence'), X(team_html, 'Team')), tag='section', title='Leadership'),
        C('sec sec-alt', C('wrap', sec_head('Credentials', 'Certifications We Boast', 'Our team holds industry-recognised certifications across Salesforce, Zoho, and enterprise platforms — ensuring every engagement is backed by proven technical expertise.'), X(cert_html, 'Certifications')), tag='section', title='Certifications'),
        C('sec careers', C('wrap', C('careers-card',
            H('Grow Your Career', 'p', 'eyebrow tx'), H("We're a community of innovators, problem solvers, and dreamers.", 'h2'),
            T("<p>We take pride in delivering top-tier Salesforce solutions to our clients, helping businesses of all sizes thrive in today's fast-paced digital landscape.</p>", 'sec-intro'),
            X(btn('Join Our Team', 'https://careers.simpliigence.com/jobs/Careers', 'gold', 'lg', True, ' rel="noopener"'), 'Button'))), tag='section', title='Careers'),
        faq([
            ('When was Simpliigence founded?', 'Simpliigence was founded in 2020.'),
            ('Who leads Simpliigence?', 'Raghu Seetharam (Founder &amp; CEO), Vivin Deshpande (Co-founder &amp; CTO) and Sudha R (Co-founder), with a leadership team across the US, Canada, and India.'),
            ('Which Salesforce accreditations does Simpliigence hold?', 'Simpliigence is a Salesforce Accredited Partner in Sales, Agentforce Services, and Small Business, and the team holds Salesforce certifications from Administrator to Application, Data and Sharing &amp; Visibility Architect.'),
            ('How many projects has Simpliigence delivered?', '300+ successful projects across 9+ industries, for 125+ clients.'),
        ]),
        cta_band(),
    ]


def customers():
    grid = '<ul class="logo-grid">' + ''.join(f'<li>{logo_img(f, a)}</li>' for f, a in CLIENT_LOGOS) + '</ul>'
    qs = [('Simpliigence delivered our Salesforce Sales Cloud implementation to go-live on schedule, including a complex build and a sizeable data migration. The team was responsive, collaborative and closely engaged through hypercare, working through issues with us rather than around us. We\'re continuing with them for ongoing support and would recommend them.', 'George Oloyede', 'Project Manager, QuData'),
          ('Simpliigence took the time to understand our business and customized Salesforce to fit our needs in a practical, cost-effective way. What stood out most was their responsiveness, personal attention, and ability to deliver solutions without unnecessary complexity. We continue to work with them and would confidently recommend Simpliigence to any organization looking for a trusted Salesforce partner.', 'David Balkan', 'CEO - Balkan Sewer And Water Main Service'),
          ('Implementing Salesforce is a large project, we built out lead capture, sales, project management, and field service all in one platform, so having a partner that is responsive and constantly engages feedback is critical for success. The Simpliigence team brought constant positive energy throughout the project and was willing and able to solve problems as they arose. Simply put, they did what they said they would do.', 'Lars Nicholson', 'Owner / General Manager - Above All Roofing &amp; Exteriors'),
          ("We appreciated that Simpliigence utilized Salesforce's out-of-the-box features wherever possible and limited custom code, allowing for easier adjustments later on.", 'Paul Schneider', 'PhD, Senior VP, Business Development - dominKnow')]
    qhtml = '<div class="quotes">' + ''.join(quote(t, n, r) for t, n, r in qs) + '</div>'
    return [
        page_hero([HOME, ('Customers', None)], 'Customers', 'Our Customers Define Us',
                  "We're a Margin &amp; Commercial Operations Infrastructure Partner; not simply a Salesforce integrator. We fix the fragmented layer between ERP, CRM and manual workflows.", None,
                  [btn('Talk to a Solution Architect', CONTACT)]),
        C('sec', C('wrap', sec_head(None, 'Our Valued Clients'), X(grid, 'Client logos')), tag='section', title='Our Valued Clients'),
        C('sec sec-alt', C('wrap', sec_head('In their words', 'What our customers say'), X(qhtml, 'Testimonials')), tag='section', title='Testimonials'),
        cta_band(),
    ]


def talk():
    form_head = '<p class="form-h">Talk to a Solution Architect</p>'
    li = lambda xs: '<ul class="tags">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
    cred = (f'<div class="cred"><div class="cred-nums"><div class="stat"><b>120+</b><span>certifications</span></div><div class="stat"><b>150+</b><span>years of combined CRM experience</span></div>'
            f'<p class="cred-note">We\'ve seen the edge cases. We can build for them.</p></div>'
            f'<div class="cred-lists"><div><p class="cap-h">Connected Architecture</p>{li(["Sales", "Service", "Revenue", "Field Service", "Data 360", "Contract Management", "MCP"])}'
            f'<p class="cred-sub">Across our core verticals, we\'ve built deep enough to know what generic implementation gets wrong.</p></div>'
            f'<div><h3 class="cap-h">Industry Expertise</h3>{li(["Financial Services", "Manufacturing", "Construction", "Consumer Goods", "Health &amp; Life Sciences", "Data &amp; Infrastructure"])}</div></div></div>')
    nxt = ('<ol class="steps steps-3"><li><span class="st-n">01</span><p>We send you an email or propose a meeting.</p></li>'
           '<li><span class="st-n">02</span><p>We review your environment and business context together.</p></li>'
           '<li><span class="st-n">03</span><p>We discuss structure, predictability, and next steps.</p></li></ol>'
           '<div class="no-list"><ul class="tags tags-x"><li>No pitch deck</li><li>No obligation</li><li>No generic discovery script</li></ul><h3>Just a focused architectural lens, By Design</h3></div>')
    leads = '<div class="leads">' + ''.join(f'<a class="lead" href="mailto:{e}"><span class="q-av">{i}</span><span><h3>{n}</h3><small>{e}</small></span>{ic("mail")}</a>'
                                            for n, e, i in [('Raghu Seetharam', 'raghu.seetharam@simpliigence.com', 'RS'), ('Scott Murray', 'scott.murray@simpliigence.com', 'SM')]) + '</div>'
    aside = C('ph-form', X(form_head, 'Form title'), S('[fluentform id="3"]', 'form-sc'), tag='aside', title='Form')
    return [
        page_hero([HOME, ('Talk to a Solution Architect', None)], 'Architecture Review — By Design', 'A 20-minute conversation is designed to help you evaluate:',
                  'Growth creates opportunity. It also creates structural decisions.', None, None, aside=C('ph-side', aside), cls='ph-contact',
                  after=ul(['Prioritization clarity', 'Roadmap alignment', 'Governance structure', 'Technical debt exposure', 'AI readiness foundations'], 'checks ph-checks')),
        C('sec', C('wrap', sec_head('Credibility', 'Architects, By Design', 'Most teams know the platform. Ours knows the industries it serves.'),
                   T('<p>We design for what holds up long after go-live. Two decades of CRM work means we catch the pattern before it becomes the problem. Integration and data at scale are where we start, not where we struggle. Governance and security are built in from day one — and we work off a system of levers, so the gains hold.</p>', 'lead-p'),
                   X(cred, 'Credibility')), tag='section', title='Credibility'),
        C('sec sec-alt', C('wrap', sec_head(None, 'What Happens Next'), X(nxt, 'Steps')), tag='section', title='What Happens Next'),
        C('sec', C('wrap', sec_head(None, 'Direct Line to Leadership'), X(leads, 'Leaders')), tag='section', title='Direct Line to Leadership'),
        faq([
            ('What happens in the architecture review?', 'A 20-minute conversation that helps you evaluate prioritization clarity, roadmap alignment, governance structure, technical debt exposure, and AI readiness foundations.'),
            ('Is there a cost or obligation?', 'No. There is no pitch deck, no obligation, and no generic discovery script: just a focused architectural lens.'),
            ('What happens after I submit the form?', 'We send you an email or propose a meeting, review your environment and business context together, then discuss structure, predictability, and next steps.'),
            ('Can I contact Simpliigence directly?', 'Yes. Call +1 (973) 218-4840 (USA) or +1 (548) 325-8910 (CA), email bydesign@simpliigence.com, or write to our leadership directly.'),
        ]),
    ]


def insights():
    return [
        page_hero([HOME, ('Insights', None)], 'Insights', 'Salesforce Insights',
                  'Explore insights on Salesforce architecture, integrations, enterprise operations, and platform design from the Simpliigence team.'),
        C('sec sec-tight', C('wrap', S('[sbd_insights layout="archive" count="9"]')), tag='section', title='All articles'),
        cta_band(),
    ]


PRIVACY = [
    ('Information We Collect', 'We collect various types of personal information to provide and improve our services. This may include your full name, email address, phone number, job title, company name, and location. We may also collect technical data such as IP addresses, browser type, device information, and how you interact with our website. Additionally, cookies and similar technologies are used to enhance your user experience and help us understand website traffic patterns. We may also receive your information from third-party sources, including public databases, partners such as Salesforce, and marketing platforms.'),
    ('How We Use Your Information', 'Your data is used to operate, improve, and personalize our services. This includes responding to inquiries, delivering services and support, processing payments, sending updates or newsletters, and complying with legal obligations. We may also use your data to enhance security and detect fraudulent activity. For marketing purposes, we will only use your information with your explicit consent, which you may withdraw at any time.'),
    ('Legal Basis for Processing', 'We process your information on legal bases depending on your location, such as your consent, the necessity to fulfill contractual obligations, legal compliance, or our legitimate interest in improving services and ensuring effective communication.'),
    ('Sharing Your Information', 'Simpliigence does not sell your personal information. However, we may share it with trusted third-party service providers such as CRM platforms, hosting providers, or analytics tools, all of whom are contractually obligated to protect your data. Your information may also be shared with legal authorities if required by law, or in the event of a merger, acquisition, or restructuring of our business.'),
    ('Data Retention', 'We retain your data only as long as necessary for the purposes outlined in this policy or as required by applicable laws. After this period, your information is either deleted securely or anonymized.'),
    ('Your Rights', 'Depending on your jurisdiction, you may have rights over your personal data, such as the right to access, correct, delete, or object to processing. You may also request to receive your data in a portable format or withdraw consent for marketing communications. To exercise these rights, please contact us at <a href="mailto:marketing@simpliigence.com">marketing@simpliigence.com</a>.'),
    ('Data Security', 'We implement industry-standard security measures to protect your information from unauthorized access, disclosure, alteration, or destruction. These safeguards include SSL encryption, secure infrastructure, restricted access, and staff training.'),
    ('International Data Transfers', 'As a global business, your personal data may be transferred and processed outside your country of residence. We ensure that such transfers are carried out with appropriate legal safeguards in compliance with international data protection laws.'),
    ('Children’s Privacy', 'Our services are not intended for children under 16 years of age. We do not knowingly collect data from minors. If we discover that we have collected information from a child, we will delete it promptly.'),
    ('Third-Party Links', 'Our website may contain links to third-party websites. We are not responsible for the privacy practices or content of those sites and encourage you to review their privacy policies before providing any personal information.'),
    ('Changes to This Policy', 'We reserve the right to update this Privacy Policy from time to time. Any changes will be reflected on this page with a new effective date. Continued use of our services after changes indicates your acceptance of the revised policy.'),
]


def privacy():
    slug = lambda t: re.sub('[^a-z]+', '-', t.lower()).strip('-')
    toc = '<nav class="toc" aria-label="On this page"><p class="cap-h">On this page</p><ol>' + ''.join(f'<li><a href="#{slug(t)}">{t}</a></li>' for t, _ in PRIVACY) + '<li><a href="#contact-us">Contact Us</a></li></ol></nav>'
    body = ('<p>At Simpliigence Technologies Pvt. Ltd. (“Simpliigence”, “we”, “our”, or “us”), your privacy is of paramount importance to us. This Privacy Policy explains how we collect, use, share, and protect your personal information when you engage with our website, services, or communications. By interacting with us, you consent to the data practices described in this policy.</p>'
            + ''.join(f'<h2 id="{slug(t)}">{t}</h2><p>{d}</p>' for t, d in PRIVACY)
            + '<h2 id="contact-us">Contact Us</h2><p>If you have any questions, concerns, or requests related to this Privacy Policy or your personal information, please get in touch with us at: Simpliigence Technologies Pvt. Ltd.</p>'
              '<ul><li>Phone: +1 (973) 218-4840</li><li>Website: <a href="https://www.simpliigence.com">www.simpliigence.com</a></li><li>Email: <a href="mailto:marketing@simpliigence.com">marketing@simpliigence.com</a></li></ul>')
    return [
        page_hero([HOME, ('Privacy Policy', None)], 'Legal', 'Privacy Policy', None, None, None),
        X('<p class="legal-meta wrap"><span>Last updated <time datetime="2026-10-13">Oct 13, 2026</time></span><span>Read time 3 min</span></p>', 'Updated'),
        C('sec sec-tight', C('wrap legal', X(toc, 'Contents'), T(body, 'prose')), tag='section', title='Policy'),
    ]
