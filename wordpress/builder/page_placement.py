"""Placement By Design (exact live-site wording, sources kept)."""
from el import C, H, T, X, S
from parts import *


def src(n):
    return f'<sup><a href="#src-{n}" aria-label="Source {n}">{n}</a></sup>'


def build():
    pdf_case = '#case'
    stats = [('71%', 'of tech leaders say skills shortages delayed projects in the past year', 'Robert Half, 2026', 1),
             ('64%', 'of tech leaders say skills gaps are holding back AI integration, the most affected project type', 'Robert Half, 2026', 1),
             ('51%', 'of tech leaders now report an AI skills shortage, up from 28% a year earlier', 'Nash Squared, 2025', 2),
             ('56 days', 'average time to fill a tech role in the US and Canada', 'Workable', 3)]
    stat_html = '<div class="stats cols-4">' + ''.join(f'<div class="stat"><b>{v}</b><p>{t}</p><small><a href="#src-{n}">{s}</a></small></div>' for v, t, s, n in stats) + '</div>'
    pains = [('Specialist seats stay open for months', f'Scarcity is concentrated in senior, specialized roles: data engineers, senior software engineers and cloud architects. {src(4)} Software developer unemployment sits at 3.1% and security analysts at 2.7%, so the people you need already have jobs. {src(1)}', 'every open seat pushes back a release, a migration or an AI pilot.'),
             ('Every enterprise is chasing the same people', f'Financial services alone posted close to 100,000 tech roles last year. Security postings more than doubled, and AI, ML and data science postings rose 163%. {src(1)}', 'longer searches, rising offers and strong candidates lost to faster employers.'),
             ("Permanent headcount doesn't flex with projects", 'A cloud migration, an EHR go-live or a peak retail season needs capacity now and less of it later. Hiring full time for a 9-month push leaves you overstaffed when it ends.', 'teams stretched thin during the push, or payroll carried long after it.')]
    pain_html = '<div class="cards cols-3">' + ''.join(f'<article class="card"><span class="num">{i:02d}</span><h3>{t}</h3><p>{d}</p><p class="cost"><b>The cost:</b> {c}</p></article>' for i, (t, d, c) in enumerate(pains, 1)) + '</div>'
    rows = [('Specialist roles open for 50+ days', 'A standing network across AI/ML, .NET, Java, cloud and security, screened before you see a single profile', 'Shortlists in 48 to 72 hours, so work starts weeks sooner'),
            ('Competing with every enterprise for the same engineers', 'Recruiters who speak the stack and the industry, with reach across North America and India', 'Access to people who are not on the job boards'),
            ('Projects that need capacity now, not forever', 'Contract, contract-to-hire, direct hire and SOW teams that scale with each phase', 'Ramp from 20 to 100+ resources without adding permanent headcount'),
            ('Hiring teams buried in AI-written resumes', 'Technical screening by engineers, not keyword filters', 'Fewer interviews per hire and fewer mismatches'),
            ('AI programs stalled for lack of builders', 'Engineers with hands-on GenAI, agent workflow and LLM orchestration experience', 'AI roadmaps that move from pilot to production')]
    table = ('<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">What you face</th><th scope="col">What we do</th><th scope="col">What changes</th></tr></thead><tbody>'
             + ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</tbody></table></div>')
    models = [('Contract Staffing', 'Specialists who join for a defined project or season and roll off cleanly when it ends.', 'a migration, launch or peak season needs extra hands for 3 to 12 months.', 'capacity on day one, with no permanent payroll after the work ships.'),
              ('Contract-to-Hire', 'See someone deliver on real projects before you make the offer.', 'the role is long term but the fit matters too much to judge from interviews alone.', 'permanent hires with a proven track record inside your team.'),
              ('Direct Hire', 'Pre-vetted candidates for permanent roles, screened for technical depth and how they work with your people.', 'the role carries long-term ownership of a platform, product or team.', 'the right person in the seat, without months of internal sourcing.'),
              ('SOW Delivery Teams', 'A dedicated team that owns a defined outcome end to end under a Statement of Work.', 'you need a result, like a cloud migration or platform build, rather than individual seats.', 'one accountable partner for scope, timeline and quality, scaled from 20 to 100+ people as the program needs.')]
    model_html = '<div class="cards cols-2">' + ''.join(f'<article class="card model"><h3>{t}</h3><p>{d}</p><dl><div><dt>Best when</dt><dd>{b}</dd></div><div><dt>Outcome</dt><dd>{o}</dd></div></dl></article>' for t, d, b, o in models) + '</div>'
    proc = [('Discovery', 'Day 1', 'We learn what you are building, your stack and your deadline.'),
            ('Role Design', 'Days 1 to 2', 'Skills, seniority and engagement model agreed with your hiring manager.'),
            ('Shortlist', '48 to 72 hours', 'Three to five engineer-screened candidates, not a stack of resumes.'),
            ('Start', '2 to 3 weeks', 'Interviews, offers, onboarding and access handled with you.'),
            ('Scale and Review', 'ongoing', 'Add, convert or roll off as the work changes, with regular check-ins on delivery.')]
    proc_html = '<ol class="steps">' + ''.join(f'<li><span class="st-n">{i:02d}</span><h3>{t}</h3><p class="st-when">{w}</p><p>{d}</p></li>' for i, (t, w, d) in enumerate(proc, 1)) + '</ol>'
    inds = [('Financial Services', 'Banking, lending, credit, insurance, fintech and wealth management.',
             f'Financial services posted close to 100,000 tech roles last year, tied for the most of any industry. {src(1)} Teams are modernizing core systems, building fraud and risk models, automating underwriting and opening up banking APIs, often all at once and all under regulatory scrutiny.',
             'Senior Java and Spring Boot developers, .NET Core microservices engineers, cloud security architects, ML engineers for fraud and risk, Agile practice leads.',
             'modernization and AI programs staffed by people who have shipped in regulated environments, so releases hold their dates and stay audit-ready.'),
            ('Healthcare &amp; Life Sciences', 'Health systems, health tech and clinical operations.',
             f"For five straight years, healthcare CIOs have named IT talent strain a leading operational burden, and 39% call retaining and budgeting for qualified IT staff their single biggest IT challenge. {src(5)} EHR and EPIC integrations, HIPAA-compliant portals and cloud migrations can't wait for a full hiring cycle.",
             'EPIC certified analysts and integrators, health tech engineers (.NET and Java), data pipeline engineers (GCP and Azure), cloud and DevSecOps engineers.',
             'integrations and portals delivered by people fluent in HIPAA and clinical workflows, with surge capacity ready for go-lives.'),
            ('Retail &amp; E-Commerce', 'Consumer brands, digital commerce and retail operations.',
             f"46% of retail and consumer goods companies now name the AI talent shortage as their top barrier to adoption, up from 31% a year earlier, while 92% plan to grow AI budgets. {src(6)} Add omnichannel fulfillment, inventory forecasting and a peak season that doesn't move.",
             'Full-stack developers (Java, React, .NET), cloud solutions architects, predictive analytics specialists, cybersecurity engineers.',
             'platform work finished ahead of peak, with contract capacity that scales up for the season and back down after it.')]
    ind_html = '<div class="inds">' + ''.join(f'<article class="ind"><h3>{t}</h3><p class="ind-sub">{s}</p><dl><div><dt>The pressure</dt><dd>{p}</dd></div><div><dt>Roles we place</dt><dd>{r}</dd></div><div><dt>The outcome</dt><dd>{o}</dd></div></dl></article>' for t, s, p, r, o in inds) + '</div>'
    case = (f'<article class="case" id="case"><div class="case-top"><p class="eyebrow">In Practice</p><h2>The Engineers Behind an Agentic AI Platform for Investment Banking</h2>'
            '<ul class="tags"><li>Python GenAI</li><li>.NET Core</li><li>React JS</li><li>AWS</li></ul></div><div class="case-cols">'
            '<div><h3>The challenge</h3><p>A global fintech company serving investment banks needed bankers to turn large volumes of company, market and deal data into client-ready material on tight deadlines. Research, pitching and monitoring ran on disconnected tools, and more output meant more analysts.</p></div>'
            '<div><h3>What we built</h3><p>Our engineers joined the core team and delivered across the full stack: Python GenAI agent workflows and LLM orchestration, .NET Core APIs and audit trails, a React banker workspace with an Excel add-in, and a secure, auto-scaling, model-agnostic AWS platform. Experts review every AI output before it reaches a client.</p></div>'
            '<div><h3>The result</h3><p>Client-ready drafts in a fraction of the time, more coverage and mandates per team without new headcount, and AI output that is traceable and audit-ready.</p></div></div></article>')
    eng = [('125+', 'technology professionals', 'Across AI, engineering, cloud, security and Salesforce'),
           ('20 to 100+', 'resources in six months', 'How fast we have helped enterprises scale delivery teams'),
           ('24x7x365', 'delivery coverage', 'North America and India teams working across time zones'),
           ('4', 'engagement models', 'Contract, contract-to-hire, direct hire and SOW, under one partner')]
    eng_html = '<div class="stats cols-4 stats-band">' + ''.join(f'<div class="stat"><b>{v}</b><span>{l}</span><p>{d}</p></div>' for v, l, d in eng) + '</div>'
    results = [('Time to shortlist', 'hours from role sign-off to qualified candidates in front of you'), ('Time to start', 'days from shortlist to a productive engineer on your team'),
               ('Interview-to-offer ratio', 'how many interviews it takes to make a hire'), ('Retention and conversion', 'how many placements stay, extend or convert to full time'),
               ('Delivery impact', 'the releases, migrations and go-lives our people helped land on time')]
    res_html = '<ul class="metrics">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in results) + '</ul>'
    sources = [('71% delays, 49% canceled, AI integration 64%, ~100,000 financial services tech roles, AI/ML postings up 163%, security postings up 124%, developer unemployment 3.1%, security analysts 2.7%', 'Robert Half, 2026 Technology job market'),
               ('51% AI skills shortage, up from 28%', 'Nash Squared / Harvey Nash Digital Leadership Report 2025'),
               ('56 days to fill a tech role, US and Canada', 'Workable, key hiring metrics for tech roles'),
               ('Scarcity concentrated in data engineers, senior software engineers, cloud architects', 'ManpowerGroup IT World of Work 2025, via Staffing Industry Analysts'),
               ('39% of healthcare CIOs, talent strain five years running', 'Stoltenberg 12th Health IT Industry Outlook, via Health IT Answers'),
               ('46% retail and CPG AI talent barrier (from 31%), 92% growing AI budgets', 'Nvidia State of AI in Retail and CPG 2026, via RetailWire'),
               ('125+ professionals, 20 to 100+ in six months, 24x7x365', 'Simpliigence Expertise page and homepage')]
    src_html = '<ol class="sources">' + ''.join(f'<li id="src-{i}"><span>{a}</span> <cite>{b}</cite></li>' for i, (a, b) in enumerate(sources, 1)) + '</ol>'

    return [
        page_hero([('Home', '/'), ('Expertise', '/expertise/'), ('Placement By Design', None)], 'Placement By Design',
                  "Your Roadmap Shouldn't Wait on Open Roles", 'Enterprise IT Staffing for Financial Services, Healthcare and Retail',
                  [f'71% of technology leaders say skills shortages delayed their projects in the past year, and 49% saw projects canceled outright. {src(1)} How important is the placement of pre-vetted AI/ML, engineering, cloud, security and Salesforce talent in weeks, not months, so your AI, security and modernization work moves on your schedule?'],
                  [btn('Talk to a Solution Architect', CONTACT)], chips='Placement By Design',
                  aside=X('<aside class="ph-card"><ul class="ph-facts"><li><b>125+</b> technology professionals</li><li><b>20 to 100+</b> resources ramped in six months</li><li><b>24x7x365</b> delivery</li></ul><ul class="tags"><li>AI/ML</li><li>Cloud</li><li>.NET</li><li>Security</li><li>Java</li><li>Salesforce</li></ul></aside>', 'Hero facts')),
        C('sec', C('wrap', sec_head('Why It Matters', "The Work Is Ready. The Talent Isn't.", 'AI, security and modernization programs are landing on the same teams at the same time. The engineers who can build them are scarce, and every week a seat stays open is a week the roadmap slips.'),
                   X(stat_html, 'Stats'), X(pain_html, 'Problems')), tag='section', title='Why It Matters'),
        C('sec sec-alt', C('wrap', sec_head('Placement By Design', 'Talent Matched to the Work, Not Just the Job Title', 'We start with what you are building, then find people who have built it before.'), X(table, 'Comparison table')), tag='section', title='Talent Matched to the Work'),
        C('sec', C('wrap', sec_head('Our Approach', 'Pick the Model That Fits the Work', 'Scale up for a modernization push, hold steady through delivery, and keep the people you want.'), X(model_html, 'Models')), tag='section', title='Engagement models'),
        C('sec steps-sec', C('wrap', sec_head(None, 'From Open Role to Productive Team in Weeks'), X(proc_html, 'Process')), tag='section', title='Process'),
        C('sec', C('wrap', sec_head(None, 'Talent That Knows Your Industry', 'Every sector has its own systems, rules and pressure points. We staff to the work in front of you, not just the job title.'), X(ind_html, 'Industries')), tag='section', title='Industries'),
        C('sec sec-alt', C('wrap', X(case, 'Case study')), tag='section', title='Case study'),
        C('sec', C('wrap', sec_head(None, 'Built by Engineers, for Engineering Teams', 'We are a technology consultancy first. The same architects who design AI and Salesforce platforms for our clients help screen the people we place.'), X(eng_html, 'Numbers')), tag='section', title='Built by Engineers'),
        C('sec sec-alt', C('wrap split',
            C('split-main', H('Results You Can Hold Us To', 'h2'), T('<p>Staffing should show up in delivery, not just in headcount. These are the numbers we track and review with you every quarter.</p>', 'sec-intro'), X(res_html, 'Metrics')),
            C('split-side', H('Where Teams Bring Us In', 'h3', 'side-h'), X(ul(['Legacy core system modernization (.NET and Java)', 'Cloud migration to AWS, Azure or GCP', 'AI/ML and generative AI engineering, from pilot to production',
                                                     'Fraud, risk and underwriting model development', 'EHR and EPIC integration and go-live support', 'E-commerce builds and peak-season surge capacity',
                                                     'Cybersecurity and DevSecOps programs', 'Salesforce admins, developers and architects']), 'List'))), tag='section', title='Results'),
        C('sec', C('wrap split',
            C('split-main', H("Have a Role That's Been Open Too Long?", 'h2'), T('<p>Tell us what you are building and when it needs to ship. We will come back with a staffing plan and the first candidates within days.</p>', 'sec-intro'), X(btn('Talk to a Solution Architect', CONTACT), 'Button')),
            S('[sbd_contact_card]', 'split-side')), tag='section', title='Open role'),
        faq([
            ('What roles does Placement By Design fill?', 'Pre-vetted AI/ML, .NET, Java, cloud, security and Salesforce talent, from senior engineers and architects to EPIC analysts and Salesforce admins, developers and architects.'),
            ('How fast can Simpliigence send candidates?', 'Shortlists of three to five engineer-screened candidates arrive in 48 to 72 hours, with a typical start in 2 to 3 weeks.'),
            ('Which hiring models are available?', 'Contract staffing, contract-to-hire, direct hire, and SOW delivery teams that own a defined outcome end to end.'),
            ('Which industries does Placement By Design focus on?', 'Financial services, healthcare and life sciences, and retail and e-commerce.'),
            ('How large can a placed team get?', 'We have helped enterprises scale from 20 to 100+ resources in six months, without adding permanent headcount.'),
        ]),
        C('sec sources-sec', C('wrap', H('Sources', 'h2', 'src-h'), X(src_html, 'Sources')), tag='section', title='Sources'),
        cta_band(), articles(),
    ]
