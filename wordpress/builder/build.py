"""Build every page layout + SEO data.

Outputs
  ../simpliigence-by-design/data/pages/*.json   layouts the plugin can apply (Settings > Simpliigence)
  ../simpliigence-by-design/data/pages.json     list of layouts
  ../simpliigence-by-design/data/seo-meta.json  Yoast titles and descriptions
  ../elementor-templates/*.json                 the same layouts for Elementor > Templates > Import
  ../seo/seo-meta.csv                           the SEO sheet for review
"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from el import template, dump
import page_home, page_services, page_placement, page_company

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PLUG = os.path.join(ROOT, 'simpliigence-by-design', 'data')
TPL = os.path.join(ROOT, 'elementor-templates')
SEO = os.path.join(ROOT, 'seo')
for d in (os.path.join(PLUG, 'pages'), TPL, SEO):
    os.makedirs(d, exist_ok=True)

PAGES = [
    ('home', '/', 'Home', page_home.build),
    ('expertise', '/expertise/', 'Expertise', page_services.expertise),
    ('enterprise', '/expertise/enterprise-by-design/', 'Enterprise By Design', page_services.enterprise),
    ('concierge', '/expertise/concierge-by-design/', 'Concierge By Design', page_services.concierge),
    ('salesforce', '/expertise/salesforce-by-design/', 'Salesforce By Design', page_services.salesforce),
    ('placement', '/expertise/placement-by-design/', 'Placement By Design', page_placement.build),
    ('by-design', '/simpliigence-by-design/', 'Simpliigence By Design', page_company.sbd),
    ('about', '/about-simpliigence/', 'About Simpliigence', page_company.about),
    ('customers', '/customers/', 'Customers', page_company.customers),
    ('insights', '/insights/', 'Insights', page_company.insights),
    ('contact', '/talk-to-a-solution-architect/', 'Talk to a Solution Architect', page_company.talk),
    ('privacy', '/privacy-policy/', 'Privacy Policy', page_company.privacy),
]

# Yoast SEO title (max 60) and meta description (max 160). Same keywords as today, trimmed to fit.
SEO_META = [
    ('/', 'Salesforce Consulting & Managed Services | Simpliigence',
     'Simpliigence is a Salesforce consulting partner for implementation, managed services and ERP integration. Talk to a Solution Architect today.'),
    ('/expertise/', 'Salesforce Industry Solutions & Expertise | Simpliigence',
     'Salesforce industry solutions for construction, manufacturing and financial services, from Revenue Cloud consulting to managed services.'),
    ('/expertise/enterprise-by-design/', 'Enterprise Salesforce Consulting | Enterprise By Design',
     'Enterprise Salesforce consulting for global organizations: digital transformation, system modernization, data governance and AI readiness.'),
    ('/expertise/concierge-by-design/', 'Salesforce Managed Services | Concierge By Design',
     'Flexible Salesforce managed services from $99/hour: embedded consultants, a fractional Salesforce architect and ongoing platform optimization.'),
    ('/expertise/salesforce-by-design/', 'Salesforce Implementation Partner | Salesforce By Design',
     'Salesforce implementation partner for growth-stage and mid-market companies: customization, integration, data migration and project management.'),
    ('/expertise/placement-by-design/', 'Enterprise IT Staffing for AI, Cloud & Engineering Talent',
     'Pre-vetted AI/ML, .NET, Java, cloud, security and Salesforce talent on contract, contract-to-hire or direct hire. Shortlists in 48 to 72 hours.'),
    ('/simpliigence-by-design/', 'Salesforce Architecture Consulting | Simpliigence By Design',
     'The Simpliigence By Design approach to Salesforce architecture consulting: scalable platforms designed around how your business operates.'),
    ('/about-simpliigence/', 'About Simpliigence | Salesforce Consulting Company',
     'Learn about Simpliigence, a Salesforce consulting company helping enterprises design scalable platforms through architecture-first thinking.'),
    ('/customers/', 'Customers | Salesforce Consulting Client Success',
     'See how organizations partner with Simpliigence to design, implement and run scalable Salesforce platforms, in their own words.'),
    ('/insights/', 'Salesforce Insights & Articles | Simpliigence',
     'Explore insights on Salesforce architecture, integrations, enterprise operations, and platform design from the Simpliigence team.'),
    ('/talk-to-a-solution-architect/', 'Talk to a Salesforce Solution Architect | Simpliigence',
     'Connect with a Salesforce consulting partner to discuss architecture, integrations, and managed services for your enterprise platform.'),
    ('/privacy-policy/', 'Privacy Policy | Simpliigence',
     'How Simpliigence collects, uses, shares and protects your personal data, and the rights you have over your information.'),
    # Articles whose title or description was too long
    ('/salesforce-and-quickbooks-integration/', 'Salesforce and QuickBooks Integration for SMBs',
     'Salesforce and QuickBooks integration for SMBs: streamline your workflow and free up valuable time to focus on growing your business.'),
    ('/salesforce-consulting-partner/', 'How to Choose the Best Salesforce Consulting Partner',
     'Find the best Salesforce consulting partner to maximize your investment with expert implementation, customization & ongoing business support.'),
    ('/salesforce-servicecloud/', 'Salesforce Service Cloud: Enhance Customer Support',
     'Salesforce Service Cloud enhances customer support with automation, AI insights, and seamless case management for improved service efficiency.'),
    ('/construction-operations-management-operational-control/', 'Salesforce for Construction: Keep Operational Control',
     'Salesforce for construction companies: how structured CRM design solves the coordination problems that slow scaling contractors and trades.'),
    ('/salesforce-managed-services-for-enterprise/', 'Salesforce Managed Services for Enterprise Stability',
     'As Salesforce becomes core to operations, stability depends on governance. See how enterprises use managed services to stay reliable.'),
    ('/salesforce-for-financial-operations/', 'Salesforce for Financial Operations: Architecture Matters',
     'Salesforce for financial operations needs strong architecture to manage the revenue lifecycle, integrations and automation, and to scale reporting.'),
    ('/ai-readiness-in-manufacturing/', 'AI Readiness in Manufacturing: Structured Operations',
     'How structured operations, connected systems and AI readiness help manufacturers improve revenue predictability, margins and efficiency.'),
    ('/financial-impact-framework-for-manufacturing-operations/', 'Financial Impact Framework for Manufacturing Operations',
     'How the financial impact framework for manufacturing operations improves revenue predictability, margin performance, and operational efficiency.'),
    ('/are-your-most-valuable-commercial-relationships-trapped-in-unstructured-data/', 'Commercial Relationships Trapped in Unstructured Data?',
     'How intentional commercial-data design connects Sales, Delivery, Service and Finance, improves financial outcomes and prepares you for AI.'),
    ('/agentforce-strategy-enterprise-salesforce/', 'Agentforce Strategy for Enterprise Salesforce: A Guide',
     'How to build an Agentforce strategy for enterprise Salesforce: data readiness, architecture, AI agents and scalable automation best practices.'),
    ('/agentforce-architecture-before-deployment/', 'Agentforce Architecture: A Guide for IT Leaders',
     'Agentforce deployment depends on more than agent configuration. How IT leaders design the data, integration, security and governance foundation.'),
]


def main():
    manifest = []
    for key, path, title, fn in PAGES:
        content = fn()
        fname = f'{key}.json'
        dump(os.path.join(PLUG, 'pages', fname), {'content': content})
        dump(os.path.join(TPL, f'simpliigence-{key}.json'), template(f'Simpliigence – {title}', content))
        manifest.append({'key': key, 'path': path, 'title': title, 'file': fname})
    dump(os.path.join(PLUG, 'pages.json'), manifest)

    rows = []
    for path, t, d in SEO_META:
        assert len(t) <= 60, (path, len(t), t)
        assert 110 <= len(d) <= 160, (path, len(d), d)
        rows.append({'path': path, 'title': t, 'desc': d})
    dump(os.path.join(PLUG, 'seo-meta.json'), rows)
    with open(os.path.join(SEO, 'seo-meta.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        live = json.load(open(os.path.join(os.path.dirname(__file__), 'live-meta.json')))  # snapshot of simpliigence.com
        w.writerow(['URL', 'Current title (live site)', 'Length', 'New SEO title', 'Length',
                    'Current description (live site)', 'Length', 'New meta description', 'Length'])
        for r in rows:
            url = 'https://simpliigence.com' + r['path']
            cur = live.get(url, {'title': '', 'desc': ''})
            w.writerow([url, cur['title'], len(cur['title']), r['title'], len(r['title']),
                        cur['desc'], len(cur['desc']), r['desc'], len(r['desc'])])
    print(f'{len(manifest)} layouts, {len(rows)} SEO rows')


if __name__ == '__main__':
    main()
