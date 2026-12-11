"""Expertise hub and the By Design service pages (exact live-site wording)."""
from el import C, H, T, X, S
from parts import *

HOME = ('Home', '/')
EXP = ('Expertise', '/expertise/')


def pdf_btn(path):
    return f'<a class="btn btn-ghost btn-lg" href="{path}" download>Download PDF {ic("download")}</a>'


# ---------------------------------------------------------------- Expertise
def expertise():
    offices = f'''<div class="offices">
<figure class="map"><img src="{PLUG}/world-dots.svg" alt="Map of Simpliigence delivery regions" width="1000" height="500" loading="lazy">
<span class="pin p-na" aria-hidden="true"></span><span class="pin p-eu" aria-hidden="true"></span><span class="pin p-in" aria-hidden="true"></span></figure>
<div class="office-list">
<article class="office"><span class="mi">{ic("pin")}</span><div><h3>North America Operations</h3><p>Strategic consulting, stakeholder management, and executive alignment</p></div></article>
<article class="office"><span class="mi">{ic("pin")}</span><div><h3>India Development Centers</h3><p>Technical delivery, custom development, and quality assurance</p></div></article>
<article class="office"><span class="mi">{ic("pin")}</span><div><h3>European Support</h3><p>Strategic consulting, concierge support, enterprise solutions</p></div></article>
</div></div>'''
    groups = [
        ('Industries', ['Salesforce for Construction', 'Salesforce Manufacturing Solutions', 'Salesforce Financial Services Consulting', 'SaaS &amp; Technology', 'Non-Profit']),
        ('Clouds', ['Sales', 'Service', 'Marketing', 'Field Service', 'Revenue Cloud (CPQ) — Salesforce Revenue Cloud Consulting', 'MuleSoft', 'Slack']),
        ('Capabilities', ['Integration, data migration, devOps', 'AI &amp; Automation (Agentforce)', 'Governance &amp; Security', 'Document Generation', 'Platform Audit']),
    ]
    lists = '<div class="lists cols-3">' + ''.join(f'<article class="list-card"><h3>{t}</h3>{ul(i)}</article>' for t, i in groups) + '</div>'
    svc_cards = '<div class="cards cols-4">' + ''.join(
        f'<a class="card card-link" href="{h}"><span class="mi">{ic(i)}</span><h3>{t}</h3><span class="link">Learn more {ic("arrow")}</span></a>' for t, h, i in SERVICES) + '</div>'
    return [
        page_hero([HOME, ('Expertise', None)], 'Demand more from your Salesforce industry solutions partner.',
                  'Real Expertise Transforms Businesses.',
                  'Architecting competitive advantage through strategic innovation, creativity &amp; implementation is what sets you up for success.',
                  ['From Salesforce for construction to Salesforce manufacturing solutions and Salesforce financial services consulting, our cross-industry expertise means we understand your business before we touch your platform. Our Salesforce industry solutions are built around the workflows, compliance requirements, and KPIs that matter most in your sector — including Salesforce revenue cloud consulting for growth-stage and enterprise organizations alike.'],
                  [btn('Talk to a Solution Architect', CONTACT)]),
        C('sec', C('wrap', sec_head('Categories', 'Salesforce Services, <em>By Design</em>'), X(svc_cards, 'Service cards')), tag='section', title='Services'),
        C('sec sec-alt', C('wrap', sec_head('Global delivery', 'Where our teams work'), X(offices, 'Map + offices')), tag='section', title='Offices'),
        C('sec', C('wrap',
            sec_head(None, 'Salesforce Economy Leadership', 'We do more than utilize Salesforce; we define its possibilities — from Salesforce revenue cloud consulting to AI, integration, and industry-specific delivery across construction, manufacturing, and financial services.'),
            cards([('Dynamic Resource Model', 'Strategic talent placement ensuring rapid delivery and sustained growth.', 'flex'),
                   ('Experienced', 'Over 125 global professionals from various fields of expertise.', 'users'),
                   ('Scalable', "We've helped Enterprises ramp from 20 to 100+ resources in six months.", 'scale'),
                   ('Flexible Engagement', 'Dedicated teams &amp; packaged solutions aligned to your business needs.', 'layers')], 4),
            X(lists, 'Industries, clouds, capabilities')), tag='section', title='Salesforce Economy Leadership'),
        faq([
            ('Which industries does Simpliigence work with?', 'Construction, manufacturing, financial services, SaaS &amp; technology, and non-profit organizations.'),
            ('Which Salesforce clouds does Simpliigence implement?', 'Sales, Service, Marketing, Field Service, Revenue Cloud (CPQ), MuleSoft, and Slack.'),
            ('How quickly can Simpliigence scale a team?', "We've helped enterprises ramp from 20 to 100+ resources in six months, backed by over 125 global professionals."),
            ('Where are Simpliigence delivery teams?', 'North America operations lead strategic consulting and executive alignment, India development centers handle technical delivery and quality assurance, and European support covers consulting, concierge support, and enterprise solutions.'),
        ]),
        cta_band(), articles(),
    ]


# ---------------------------------------------------------------- shared service-page parts
def svc_hero(name, h1, lede, more, pdf):
    return page_hero([HOME, EXP, (name, None)], name, h1, lede, more,
                     [btn('Talk to a Solution Architect', CONTACT), pdf_btn(pdf)], chips=name)


# ---------------------------------------------------------------- Enterprise By Design
def enterprise():
    caps = [('Enterprise Applications', ['Salesforce', 'ServiceNow', 'Zoho', 'HubSpot', 'Sitecore']),
            ('ERP', ['SAP', 'Oracle', 'Microsoft Dynamics', 'Sage']),
            ('Engineering Platforms', ['GitHub', 'Java', 'AWS', 'Azure']),
            ('Data &amp; AI', ['UiPath', 'Databricks', 'Lambda', 'Power BI', 'Snowflake'])]
    capg = '<div class="capgrid">' + ''.join(f'<div class="cap"><p class="cap-h">{t}</p><ul class="tags">' + ''.join(f'<li>{x}</li>' for x in i) + '</ul></div>' for t, i in caps) + '</div>'
    pdf = '/wp-content/uploads/2026/05/Enterprise-Services.pdf'
    return [
        svc_hero('Enterprise By Design', 'Scaling Salesforce Across the Enterprise <em>Enterprise Salesforce Consulting for Global Organizations</em>',
                 'For global organizations driving Salesforce digital transformation and Salesforce system AI modernization at scale.', None, pdf),
        C('sec', C('wrap',
            sec_head('Our Approach', 'Engagement models', 'Flexible enterprise Salesforce consulting engagement models designed to provide the right expertise, exactly when you need it — from Salesforce digital transformation strategy to full Salesforce system modernization.'),
            cards([('Fractional Project Support', 'Access on-demand expertise for specific projects, ensuring high-quality results without the need for full-time commitment.', 'bolt'),
                   ('Strategic Placement', 'Provide specialized talent as needed, ensuring the right resources are in place to meet project requirements.', 'users'),
                   ('Solution Studio', 'Free consulting for Proof of Concept (PoC) creation, reducing risks, and testing solutions before full-scale implementation.', 'target'),
                   ('COE Model', 'Co-create a center of excellence to drive long-term, sustainable innovation within your organization.', 'badge'),
                   ('BOT (Build-Operate-Transfer) Model', 'We build, operate, and seamlessly transfer fully operational teams for you to own and run.', 'flow')], 3)),
          tag='section', title='Our Approach'),
        steps(DEFAULT_STEPS),
        use_cases(['Enterprise architecture solutioning', 'Global Salesforce rollout planning', 'Salesforce data governance and center of excellence setup',
                   'Multi-org consolidation, architecture, and Salesforce AI readiness', 'Compliance and security alignment',
                   'Integration strategy (ERP, CPQ, marketing systems)', 'Salesforce performance optimization at scale'], pdf, 'Enterprise Services PDF'),
        C('sec sec-alt', C('wrap', sec_head(None, 'Technical Capabilities'), X(capg, 'Capabilities')), tag='section', title='Technical Capabilities'),
        faq([
            ('What is Enterprise By Design?', 'Enterprise By Design is Simpliigence’s enterprise Salesforce consulting model for global organizations driving Salesforce digital transformation and system modernization at scale.'),
            ('Which engagement models are available?', 'Fractional Project Support, Strategic Placement, Solution Studio (free Proof of Concept consulting), a co-created Center of Excellence (COE) model, and Build-Operate-Transfer (BOT) teams.'),
            ('Can Simpliigence build a Proof of Concept before full implementation?', 'Yes. Solution Studio provides free consulting for Proof of Concept (PoC) creation, so you can reduce risk and test solutions before full-scale implementation.'),
            ('Which systems does Simpliigence integrate with Salesforce?', 'Enterprise applications such as ServiceNow, Zoho, HubSpot and Sitecore; ERPs such as SAP, Oracle, Microsoft Dynamics and Sage; and data and AI platforms such as Databricks, Power BI and Snowflake.'),
        ]),
        cta_band(), articles(),
    ]


# ---------------------------------------------------------------- Concierge By Design
def concierge():
    pdf = '/wp-content/uploads/2026/05/Concierge-Services.pdf'
    plan = lambda name, sub, price, per, items, best, feat=False: (
        f'<article class="plan{" plan-feat" if feat else ""}"><h3>{name}</h3><p class="plan-sub">{sub}</p>'
        f'<p class="price"><b>{price}</b><span>/{per}</span></p>{ul(items)}<p class="plan-best">{best}</p>'
        f'<a class="btn btn-{"primary" if feat else "ghost"} btn-md" href="{CONTACT}">Talk to an Architect {ic("arrow")}</a></article>')
    plans = ('<div class="plans">'
             + plan('Pay-As-You-Go', 'For when you just need a hand, now and then.', '$99', 'hour',
                    ['User maintenance, small enhancements, and UI updates', 'Workflows and basic automations', 'Reporting support, troubleshooting, and data cleanup', 'Billed only for the hours you actually use'],
                    'Best for teams with the occasional fix or a one-off backlog to clear.')
             + plan('Unlimited Lite', "Everything in Pay-As-You-Go, plus a team that's always on.", '$1,999', 'month',
                    ['Unlimited admin and enhancement requests (small to medium)', 'Reporting designs and basic dashboards', 'Quarterly business review'],
                    'Best for growing teams that need steady, predictable support without hiring a full-time admin.', True)
             + plan('Unlimited Full', 'Our most complete plan, built for orgs where Salesforce runs the business.', '$2,999', 'month',
                    ['Everything in Unlimited Lite', 'Unlimited admin and enhancement requests (all sizes)', 'Advanced reporting designs and dashboards', 'Monthly business review'],
                    'Best for teams with an active backlog that want admin, development, and strategic guidance in one place.')
             + '</div>'
             + f'<div class="plan-custom"><div><h3>Need something different? Let\'s build it around you.</h3><p>Every business runs Salesforce differently. If none of these fit, tell us what you need and we\'ll shape a plan and a price around it. No pressure, no long sales cycle.</p></div>'
             + f'<div class="ctas"><a class="btn btn-gold btn-md" href="mailto:bydesign@simpliigence.com">Book a Free Health Check</a><a class="btn btn-ghost btn-md" href="{CONTACT}">Talk to an Architect {ic("arrow")}</a></div></div>'
             + '<p class="plan-note">Month-to-month. Pause anytime. A full-time Salesforce admin runs about $120k a year. Concierge starts at $99/hour.</p>')
    team = ul(['Dedicated account manager', 'Salesforce business analyst',
               'Fractional Salesforce architect oversight for strategic accounts — driving ongoing Salesforce platform optimization across your org'], 'checks')
    return [
        svc_hero('Concierge By Design', 'Aligning Technology Enhancements With Business Goals <em>Your Dedicated Salesforce Support Partner</em>',
                 'Short-term tasks (prescribed by you) + long-term strategy (with our partnership).',
                 ["Our Salesforce managed services are built for growing businesses that need flexible scaling support. Whether you're automating your first workflow or building toward AI-ready architecture, our Salesforce support partner model meets you where you are with embedded Salesforce consultants and a fractional Salesforce architect available on demand."], pdf),
        C('sec', C('wrap',
            sec_head('Our Approach', '[Capability + Bandwidth] On Demand'),
            cards([("Expert support when it's needed", 'Embedded Salesforce consultants and a fractional Salesforce architect ready to step in quickly when additional capability is required; from architecture guidance to day-to-day Salesforce platform optimization.', 'headset'),
                   ('Capacity that adapts to your workload', 'Workloads change. Support can scale up or down depending on project demand, internal bandwidth, or hiring gaps.', 'scale'),
                   ('Simple engagement model', 'Work moves forward based on real needs; without long-term retainers or rigid commitments.', 'flex')], 3)),
          tag='section', title='Our Approach'),
        steps(DEFAULT_STEPS),
        use_cases(['Reporting &amp; dashboard development', 'Workflow automation &amp; Flow Builder', 'Calendar &amp; scheduling logic',
                   'Salesforce org health audits &amp; cleanup', 'Maintenance and advanced reports', 'Quote-to-service mapping',
                   'Data model optimization &amp; field rationalization', 'Integration assistance (email, QuickBooks, softphone)',
                   'User training, admin support &amp; task management', 'And many more…'], pdf, 'Concierge Services PDF'),
        C('sec pricing sec-alt', C('wrap',
            C('pr-head',
              C('pr-copy', H('Concierge Pricing', 'p', 'eyebrow tx'), H('Support that scales with how you actually work', 'h2'),
                T('<p>No long-term retainers. Flexible plans that adapt to your needs.</p>', 'sec-intro')),
              X(quote('After working with a handful of Salesforce implementors, Simpliigence is the first to have integrity with billing, be competitively priced, deliver quick turnarounds, and maintain consistently prompt communication.', 'Scott Whitmore', 'President, Whitmore Inc', 'quote quote-sm'), 'Testimonial')),
            X(plans, 'Pricing plans')), tag='section', title='Concierge Pricing'),
        C('sec', C('wrap split',
            C('split-main', H('Delivery Team Dynamic', 'h2'), T('<p>Backed by our global team of over 125 Salesforce experts, available across time zones and project scopes.</p>', 'sec-intro')),
            X(team, 'Team list', 'split-side')), tag='section', title='Delivery Team Dynamic'),
        faq([
            ('How much do Salesforce managed services cost with Simpliigence?', 'Concierge By Design starts at $99/hour on Pay-As-You-Go. Unlimited Lite is $1,999/month and Unlimited Full is $2,999/month. Plans are month-to-month and can be paused anytime.'),
            ('Is there a long-term contract?', 'No. There are no long-term retainers: plans are month-to-month and you can pause anytime.'),
            ('What does Concierge By Design cover?', 'Reporting and dashboards, workflow automation and Flow Builder, org health audits and cleanup, data model optimization, integration assistance (email, QuickBooks, softphone), user training and admin support, and more.'),
            ('Who is on the Concierge delivery team?', 'A dedicated account manager, a Salesforce business analyst, and fractional Salesforce architect oversight for strategic accounts, backed by over 125 Salesforce experts across time zones.'),
            ('How does onboarding work?', 'Five steps: a Health Check (digital audit of your platform), Onboarding with a dedicated account manager and delivery team, a Kick-Off to stabilize and capture quick wins, Ongoing Support, and Simple Billing with clear reporting and monthly invoicing.'),
        ]),
        cta_band(), articles(),
    ]


# ---------------------------------------------------------------- Salesforce By Design
def salesforce():
    pdf = '/wp-content/uploads/2026/05/salesfoce-by-design.pdf'
    return [
        svc_hero('Salesforce By Design', "Architected For Trust <em>Designed for what's next</em>",
                 'Full-lifecycle delivery model built for growth-stage and mid-market businesses. As your dedicated Salesforce implementation partner, we deliver Salesforce customization services and Salesforce integration services aligned to your actual processes so teams adopt it and results show up.', None, pdf),
        C('sec', C('wrap',
            sec_head('Our Approach', 'Full-lifecycle Salesforce implementation'),
            cards([('Scale &amp; automation', 'Approvals, renewals, and service handoffs are streamlined through structured workflows, enabling teams to scale operations with greater consistency.', 'bolt'),
                   ('Plan-to-run model', 'Governance, documentation, and enablement ensure teams can confidently operate and evolve the platform as the business grows.', 'flow'),
                   ('Business-aligned setup', 'Sales, service, and revenue workflows are structured around the full customer lifecycle through our Salesforce customization services, ensuring the platform supports how teams actually operate.', 'target'),
                   ('Smart integrations', 'ERP, finance, marketing, and operational systems are connected via our Salesforce integration services — creating a unified, real-time flow of business data and anchoring every Salesforce project management engagement.', 'plug')], 2)),
          tag='section', title='Our Approach'),
        steps(DEFAULT_STEPS),
        use_cases(['Sales Cloud setup and optimization', 'Service Cloud and omni-channel deployment', 'Field Service Lightning implementation',
                   'Revenue Cloud (CPQ, billing)', 'Marketing Cloud &amp; MCAE integration', 'Data model design and reporting', 'AI/analytics dashboards'],
                  pdf, 'Salesforce By Design PDF'),
        faq([
            ('What is Salesforce By Design?', 'A full-lifecycle Salesforce implementation model for growth-stage and mid-market businesses, covering customization, integration, governance, and enablement aligned to your actual processes.'),
            ('Which Salesforce products does Simpliigence implement?', 'Sales Cloud, Service Cloud with omni-channel, Field Service Lightning, Revenue Cloud (CPQ, billing), Marketing Cloud and MCAE, plus data model design, reporting, and AI/analytics dashboards.'),
            ('Can Simpliigence integrate Salesforce with our ERP and finance systems?', 'Yes. ERP, finance, marketing, and operational systems are connected through our Salesforce integration services, creating a unified, real-time flow of business data.'),
            ('What happens after go-live?', 'Our plan-to-run model includes governance, documentation, and enablement, so your teams can confidently operate and evolve the platform as the business grows.'),
        ]),
        cta_band(), articles(),
    ]
