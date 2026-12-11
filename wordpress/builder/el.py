"""Tiny helpers that produce Elementor (v4, Flexbox Container) JSON.

Every section is a top-level Container named in Elementor's Navigator, so the team sees
"Hero", "Services", "FAQ" ... and can edit headings and text with normal widgets.
Complex visuals (diagram, logo strip, pricing cards) are HTML widgets.
"""
import hashlib, itertools, json

_n = itertools.count(1)


def _id(seed=''):
    return hashlib.md5(f'{seed}{next(_n)}'.encode()).hexdigest()[:7]


def C(cls, *children, tag='div', title=None):
    """Container. css class 'sbx' resets Elementor's default padding/gap so the stylesheet controls layout."""
    s = {'content_width': 'full', 'css_classes': ('sbx ' + cls).strip()}
    if tag != 'div':
        s['html_tag'] = tag
    if title:
        s['_title'] = title
    kids = [c for c in children if c]
    for k in kids:
        if k['elType'] == 'container':
            k['isInner'] = True
    return {'id': _id(cls), 'elType': 'container', 'isInner': False, 'settings': s, 'elements': kids}


def H(text, tag='h2', cls=''):
    s = {'title': text, 'header_size': tag}
    if cls:
        s['_css_classes'] = cls
    return {'id': _id(text), 'elType': 'widget', 'widgetType': 'heading', 'settings': s, 'elements': []}


def T(html, cls=''):
    s = {'editor': html}
    if cls:
        s['_css_classes'] = cls
    return {'id': _id(html[:20]), 'elType': 'widget', 'widgetType': 'text-editor', 'settings': s, 'elements': []}


def X(html, title=None, cls=''):
    s = {'html': html}
    if title:
        s['_title'] = title
    if cls:
        s['_css_classes'] = cls
    return {'id': _id(html[:20]), 'elType': 'widget', 'widgetType': 'html', 'settings': s, 'elements': []}


def S(code, cls=''):
    s = {'shortcode': code}
    if cls:
        s['_css_classes'] = cls
    return {'id': _id(code), 'elType': 'widget', 'widgetType': 'shortcode', 'settings': s, 'elements': []}


def FAQ(items, cls='faq-acc'):
    tabs = [{'_id': _id(q), 'tab_title': q, 'tab_content': a if a.startswith('<') else f'<p>{a}</p>'} for q, a in items]
    s = {'tabs': tabs, 'faq_schema': 'yes', 'title_html_tag': 'h3', 'icon_align': 'right',
         'selected_icon': {'value': 'fas fa-plus', 'library': 'fa-solid'},
         'selected_active_icon': {'value': 'fas fa-minus', 'library': 'fa-solid'}, '_css_classes': cls}
    return {'id': _id('faq'), 'elType': 'widget', 'widgetType': 'accordion', 'settings': s, 'elements': []}


def template(title, content):
    return {'version': '0.4', 'title': title, 'type': 'page',
            'page_settings': {'template': 'elementor_header_footer', 'hide_title': 'yes'},
            'content': content}


def dump(path, obj):
    with open(path, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
