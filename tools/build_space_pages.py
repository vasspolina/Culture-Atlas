#!/usr/bin/env python3
"""Build the static pages search engines read: one per space, per funder and per country, and the full sitemap.

The globe (index.html) draws every space from JavaScript, so a search engine sees one page and none of the records.
This writes, under the output folder:
    spaces/<slug>.html     one page per record: "Who funds <name>?", the funding lines, flags, press and sources
    spaces/index.html      every space by country, linking to its page
    funders/<slug>.html    one page per funder with a researched profile and two or more spaces: "<name>: which museums does it fund?"
    funders/index.html     those funders by kind
    countries/<slug>.html  one page per country with five or more spaces, each space with its funding line
    404.html               the page GitHub Pages serves for an address that does not exist
    sitemap.xml            the static pages listed in the repository's sitemap.xml, then every page above
It also writes the number of spaces into the copied static pages, where they state it (COUNT below).

Funders come from assets/hq.json (names), assets/funder-profiles.json (who they are, with sources) and
assets/money-maps.json (which records name them), the same files the globe's funder pages read. A person who gives in
their own name gets no page: these pages are for organisations.
Every line on a page is text from those files, unchanged. Each page links back to the space on the globe
(index.html?space=<id>, assets/permalinks.js). Nothing in institutions.json is changed.

The deploy runs it into _site after the other files are copied. To look at the pages locally:
    python3 tools/build_space_pages.py preview-site     (then serve preview-site/ next to a copy of assets/)
Usage: python3 tools/build_space_pages.py [out_dir]       (default: _site)
"""
import json
import re
import sys
import unicodedata
from collections import defaultdict
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'institutions.json'
BASE_SITEMAP = ROOT / 'sitemap.xml'
SITE = 'https://leavingitonthetable.com'
NAME = 'Leaving it on the table'
FLAG_SAME = {'sponsor dropped': 'Sponsor dropped under pressure', 'forced labour': 'Forced or exploited labour'}
DATE = re.compile(r'^(\d{4}-\d{2}-\d{2})[a-z]?$')   # a second batch of one day is written 2026-12-26b
MIN_COUNTRY, MIN_FUNDER = 5, 2
KINDS = [('gov', 'Public funders'), ('found', 'Foundations'), ('corp', 'Companies and sponsors'), ('priv', 'Private funders')]
# "Who funds museums in the UK?"
THE = {'UK': 'the UK', 'USA': 'the USA', 'UAE': 'the UAE', 'Netherlands': 'the Netherlands', 'Philippines': 'the Philippines',
       'Bahamas': 'the Bahamas', 'Maldives': 'the Maldives', 'Gambia': 'the Gambia', 'Czech Republic': 'the Czech Republic',
       'Dominican Republic': 'the Dominican Republic', 'United Arab Emirates': 'the United Arab Emirates'}
# A profile that opens on a person ("A Canadian home builder and art collector, ...") rather than on a body.
PERSON = re.compile(r'\b(collectors?|businessman|businesswoman|philanthropists?|investors?|heir|heiress|artist|couple|billionaire'
                    r'|entrepreneur|banker|financier|actor|actress|singer|gallerist|dealer|lawyer|politician|writer|architect|industrialist'
                    r'|patrons?|trustee|chairman|chairwoman|widow|son|daughter|founder|co-founder|husband|wife|brothers|sisters|baron|baroness)\b', re.I)
BODY = re.compile(r'\b(funds?|foundations?|trusts?|galler(?:y|ies)|governments?|network|charit(?:y|able)|compan(?:y|ies)|body|entity|authority'
                  r'|agency|bank|group|firm|association|society|institute|ministry|council|city|municipality|department|programme|program'
                  r'|organi[sz]ation|non-?profit|museums?|university|lottery|corporation|maker|retailer|house|brand|office|commission'
                  r'|executive|emirate|state|region|province|county|fair|club|grantmaker|union|embassy|church|business|studio|press|arm)\b', re.I)
SENTENCE = re.compile(r'(?<=[.!?])\s+(?=[A-Z0-9"“$£€])')
# The static pages' own statement of how many spaces there are, written again at every deploy.
COUNT = re.compile(r'\b\d,\d{3}(?= (?:museums, galleries and art spaces|cultural institutions in the atlas))')
# The atlas's favicon, as index.html has it.
ICON = re.search(r'<link rel="icon" type="image/svg\+xml" href="([^"]+)"', (ROOT / 'index.html').read_text()).group(1)
# The release number on the atlas's own CSS links (index.html), so a visitor never keeps an old copy of the CSS.
VER = re.search(r'assets/sheet\.css\?v=(\d+)', (ROOT / 'index.html').read_text()).group(1)

STYLE = """
    body{height:auto;overflow:auto;font:400 var(--fs-m)/var(--lh) var(--sans);font-feature-settings:"ss04","tnum"}
    .skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:8px;background:var(--paper);padding:4px 8px;outline:2px solid var(--focus)}
    .bar{display:flex;align-items:stretch;flex-wrap:wrap;border-bottom:1px solid var(--line);min-height:var(--bar)}
    .bar a,.bar span{display:inline-flex;align-items:center;padding:0 16px;font:400 var(--fs-l)/1 var(--sans);border-right:1px solid var(--line);text-decoration:none}
    .bar a:hover{background:var(--ink);color:var(--paper)}
    main{padding:var(--L) 16px calc(var(--L) * 3);max-width:72em}
    h1{font:400 var(--fs-l)/1.15 var(--sans);margin:0 0 var(--H);text-wrap:balance}
    h2{font:400 var(--fs-s)/var(--lh) var(--sans);margin:var(--L) 0 var(--H);padding-bottom:4px;border-bottom:1px solid var(--line);max-width:34em}
    h3{font:400 var(--fs-m)/var(--lh) var(--sans);margin:var(--H) 0 4px}
    p,li{max-width:34em;text-wrap:pretty}
    p+p{margin-top:var(--H)}
    .meta,.src{font-size:var(--fs-s);line-height:var(--lh)}
    .lead{font-size:var(--fs-l);line-height:1.3;max-width:28em;margin:var(--H) 0 0}
    ul.plain{margin:0;padding:0 0 0 1.2em}
    ul.plain li+li{margin-top:4px}
    ul.src{margin:0;padding:0 0 0 1.2em;overflow-wrap:anywhere}
    .flags{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:var(--H) 0 0;padding:0}
    .flags li{border:1px solid var(--line);border-radius:999px;padding:2px 10px;font-size:var(--fs-s)}
    .open{display:inline-block;margin-top:var(--L);padding:6px 12px;border:1px solid var(--line);border-radius:999px;text-decoration:none}
    .open:hover{background:var(--ink);color:var(--paper)}
    a:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
    ul.list{margin-top:var(--L)}.list li{max-width:52em}
    .country{margin-top:var(--L)}
    .records{columns:16em;column-gap:24px;margin:0;padding:0;list-style:none}
    .records li{break-inside:avoid;font-size:var(--fs-s);max-width:none;padding:2px 0}
"""
THEME = ('<script>(function(){var t=null;try{t=localStorage.getItem("atlas-theme")}catch(e){}'
         'if(t!=="light"&&t!=="dark")t=(window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)?"dark":"light";'
         'document.documentElement.setAttribute("data-theme",t)})()</script>')


def slug(x):
    return slug_of(x['id']) or 'space'


def place(x):
    return ', '.join(p for p in (x.get('city'), x.get('country')) if p)


def clip(s, n=158):
    s = re.sub(r'\s+', ' ', s or '').strip()
    if len(s) <= n:
        return s
    return s[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'


def url_ok(u):
    return isinstance(u, str) and re.match(r'^https?://', u)


def day(v):
    m = DATE.match(v) if isinstance(v, str) else None
    return m.group(1) if m else None


def slug_of(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def titled(question, tail=''):
    """The question first, then what fits in the 60 or so characters a search result shows."""
    for t in (f'{question}{tail} – {NAME}', f'{question} – {NAME}', f'{question}{tail}'):
        if len(t) <= 65:
            return t
    return question


def crumbs(*steps):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(((NAME, SITE + '/'),) + steps, 1)]}


def bar(*links):
    """The head bar of a page one folder down; a step without an address is the page itself."""
    li = [f'<a href="../">{NAME}</a>'] + [f'<a href="{escape(u)}">{escape(t)}</a>' if u else f'<span>{escape(t)}</span>' for t, u in links]
    return f'  <nav class="bar" aria-label="Atlas">{"".join(li)}</nav>\n'


def link(u, text=None):
    return f'<a href="{escape(u)}" rel="nofollow noopener">{escape(text or u)}</a>'


# A "Unverified:" label before a claim is not shown: the words after it stay, opening with a capital.
# The same rule as proseUnlabel in index.html, so a space's static page and its record on the globe read alike;
# tests/record-rules.test.mjs holds both to it.
UNVERIFIED = re.compile(r'(^|[.!?…:]["”’\')\]]?\s+)Unverified:\s*(\S)')


def shown(s):
    """Record text as the page shows it: escaped, without the "Unverified:" label."""
    return escape(UNVERIFIED.sub(lambda m: m.group(1) + m.group(2).upper(), s or ''))


def strings(v):
    return [s for s in (v or []) if isinstance(s, str) and s.strip()]


def head(title, desc, canon, depth, extra=''):
    up = '../' * depth
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}" />
  <link rel="canonical" href="{escape(canon)}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="{NAME}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(desc)}">
  <meta property="og:url" content="{escape(canon)}">
  <meta property="og:image" content="{SITE}/assets/icons/share-card.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/svg+xml" href="{ICON}">
  <link rel="stylesheet" href="{up}assets/atlas.css?v={VER}">
  <link rel="stylesheet" href="{up}assets/sheet.css?v={VER}">
  {THEME}
  <style>{STYLE}  </style>
  <script src="{up}assets/config.js" defer></script>
  <script src="{up}assets/analytics.js" defer></script>
{extra}</head>
'''


def ld(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'  <script type="application/ld+json">{s}</script>\n'


def space_page(x, sl, funders=(), near=(), country=None):
    d = x.get('details') or {}
    name = x['name']
    where = place(x)
    canon = f'{SITE}/spaces/{sl}.html'
    verdict = d.get('funding_verdict') or ''
    bottom = d.get('bottom_line') or ''
    title = titled(f'Who funds {name}?', ' Funding and sources')
    desc = clip(UNVERIFIED.sub(lambda m: m.group(1) + m.group(2).upper(), bottom or verdict or x.get('funding') or '')
                or f'Who funds {name}, {where}, with the sources.')
    flags = []
    for f in x.get('flags') or []:
        f = FLAG_SAME.get(f, f)
        if f not in flags:
            flags.append(f)

    org = {'@type': 'Organization', 'name': name}
    if url_ok(x.get('website')):
        org['url'] = x['website']
    if x.get('aliases'):
        org['alternateName'] = [a for a in x['aliases'] if isinstance(a, str)][:5]
    if x.get('address') or where:
        org['address'] = {'@type': 'PostalAddress', 'streetAddress': x.get('address') or None,
                          'addressLocality': x.get('city') or None, 'addressCountry': x.get('country') or None}
        org['address'] = {k: v for k, v in org['address'].items() if v}
    if x.get('year_founded'):
        org['foundingDate'] = str(x['year_founded'])
    page_ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': title, 'description': desc,
               'url': canon, 'about': org, 'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': SITE + '/'},
               'breadcrumb': crumbs(('Spaces', f'{SITE}/spaces/'),
                                    *([(x['country'], f'{SITE}/countries/{country}.html')] if country else []), (name, canon))}
    # The later of the two: a record can be added to after its details were researched.
    retrieved = max(filter(None, (day(d.get('retrieved')), day(x.get('research_retrieved')))), default=None)
    if retrieved:
        page_ld['dateModified'] = retrieved

    o = [head(title, desc, canon, 1, ld(page_ld))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the record</a>\n')
    o.append(bar(('Spaces', './'), ('Funders', '../funders/'), *([(x['country'], f'../countries/{country}.html')] if country else [])))
    o.append('  <main id="main">\n')
    o.append(f'    <h1>Who funds {escape(name)}?</h1>\n')
    meta = [where]
    if x.get('year_founded'):
        meta.append(f'founded {escape(str(x["year_founded"]))}')
    if x.get('year_closed'):
        meta.append(f'closed {escape(str(x["year_closed"]))}')
    o.append(f'    <p class="meta">{escape(" · ".join(m for m in meta if m))}</p>\n')
    if x.get('aliases'):
        al = [a for a in x['aliases'] if isinstance(a, str) and a.lower() != name.lower()]
        if al:
            o.append(f'    <p class="meta">Also known as {escape(", ".join(al[:6]))}</p>\n')
    if verdict:
        o.append(f'    <p class="lead">{shown(verdict)}</p>\n')
    if flags:
        o.append('    <ul class="flags" aria-label="Flags">' + ''.join(f'<li>{escape(f)}</li>' for f in flags) + '</ul>\n')
    o.append(f'    <a class="open" href="../?space={quote(x["id"])}">Open {escape(name)} on the globe</a>\n')

    if bottom:
        o.append('    <h2>In short</h2>\n')
        o.append(f'    <p>{shown(bottom)}</p>\n')

    about = strings(d.get('overview'))
    if about:
        o.append('    <h2>About</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li>{shown(s)}</li>' for s in about) + '</ul>\n')

    fund = strings(d.get('funding'))
    if fund or x.get('funding'):
        o.append('    <h2>Funding</h2>\n')
        if fund:
            o.append('    <ul class="plain">' + ''.join(f'<li>{shown(s)}</li>' for s in fund) + '</ul>\n')
        else:
            o.append(f'    <p>{shown(x["funding"])}</p>\n')
    if x.get('finances_note'):
        o.append(f'    <p>{shown(x["finances_note"])}</p>\n')

    if funders:
        o.append('    <h2>Funders with a page</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li><a href="../funders/{f["slug"]}.html">{escape(f["name"])}</a></li>' for f in funders) + '</ul>\n')

    # A heading with no point under it is a row that says nothing, and is left out with the rest of the empty rows.
    rfs = [r for r in d.get('red_flags') or [] if isinstance(r, dict) and r.get('heading') and strings(r.get('points'))]
    if rfs:
        o.append('    <h2>Concerns</h2>\n')
        for r in rfs:
            o.append(f'    <h3>{shown(r["heading"])}</h3>\n')
            o.append('    <ul class="plain">' + ''.join(f'<li>{shown(s)}</li>' for s in strings(r.get('points'))) + '</ul>\n')

    elif x.get('why_flagged') and x['why_flagged'].strip() != (x.get('funding') or '').strip():
        o.append('    <h2>Concerns</h2>\n')
        o.append(f'    <p>{shown(x["why_flagged"])}</p>\n')

    wc = strings(d.get('wider_context'))
    if wc:
        o.append('    <h2>Wider context</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li>{shown(s)}</li>' for s in wc) + '</ul>\n')

    press = d.get('press') if isinstance(d.get('press'), dict) else {}
    items = [i for i in press.get('items') or [] if isinstance(i, dict) and i.get('title')]
    if items or press.get('overall'):
        o.append('    <h2>Press</h2>\n')
        if press.get('overall'):
            o.append(f'    <p>{shown(press["overall"])}</p>\n')
        if items:
            li = []
            for i in items:
                t = escape(i['title'])
                if url_ok(i.get('url')):
                    t = f'<a href="{escape(i["url"])}" rel="nofollow noopener">{t}</a>'
                out = f'{escape(i["outlet"])}: ' if i.get('outlet') else ''
                li.append(f'<li>{out}{t}</li>')
            o.append('    <ul class="plain">' + ''.join(li) + '</ul>\n')

    if x.get('records_note') or x.get('affiliations_note'):
        o.append('    <h2>Records and affiliations</h2>\n')
        for k in ('records_note', 'affiliations_note'):
            if x.get(k):
                o.append(f'    <p>{shown(x[k])}</p>\n')

    srcs = []
    for s in (d.get('sources') or []) + (x.get('sources') or []):
        u = s.get('url') if isinstance(s, dict) else s
        if url_ok(u) and u not in srcs:
            srcs.append(u)
    if srcs:
        o.append('    <h2>Sources</h2>\n')
        o.append('    <ul class="src">' + ''.join(f'<li>{link(u)}</li>' for u in srcs) + '</ul>\n')
    if retrieved:
        o.append(f'    <p class="meta">Research retrieved {escape(retrieved)}.</p>\n')
    if url_ok(x.get('website')):
        o.append(f'    <p class="meta">Website: {link(x["website"])}</p>\n')
    o.append(f'    <a class="open" href="../?space={quote(x["id"])}">Open {escape(name)} on the globe</a>\n')
    if near:
        o.append(f'    <h2>More in {escape(x["city"] if near[0][0].get("city") == x.get("city") else x["country"])}</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li><a href="{s}.html">Who funds {escape(y["name"])}?</a></li>' for y, s in near) + '</ul>\n')
    if country:
        o.append(f'    <p class="meta"><a href="../countries/{country}.html">Every space in {escape(THE.get(x["country"], x["country"]))}</a></p>\n')
    o.append('  </main>\n</body>\n</html>\n')
    return ''.join(o), retrieved


def is_person(what):
    first = re.split(r'[,;.]| who | that | which ', what)[0]
    p, b = PERSON.search(first), BODY.search(first)
    return bool(p and not (b and b.start() < p.start()))


def read_funders(data):
    """Every organisation with a researched profile and MIN_FUNDER or more spaces that name it as a funder."""
    offices = json.loads((ROOT / 'assets/hq.json').read_text())['org']
    profiles = json.loads((ROOT / 'assets/funder-profiles.json').read_text())
    ids = {x['id'] for x in data}
    named = defaultdict(dict)       # funder key -> {space id: the name the record uses}
    for rec in json.loads((ROOT / 'assets/money-maps.json').read_text()):
        if rec['id'] not in ids:
            continue
        for a, b, kind in rec['edges']:
            node = rec['nodes'][b - 1] if b else None
            if a == 0 and node and kind == 'funding' and node[1] != 'link' and len(node) > 5:
                named[node[5]].setdefault(rec['id'], node[0])
    by = {}
    for key, o in offices.items():
        keys = [key, *(o.get('also') or [])]
        pr = next((profiles[k] for k in keys if k in profiles), None)
        if not pr or not pr.get('what') or (o['k'] != 'gov' and is_person(pr['what'])):
            continue
        # One body can have two offices ('artscouncilengland|UK' and '|United Kingdom'): one name, one page.
        f = by.setdefault(slug_of(o['n']), {'slug': slug_of(o['n']), 'key': key, 'name': o['n'], 'kind': o['k'], 'office': o,
                                            'profile': pr, 'spaces': {}})
        for k in keys:
            for i, n in named.get(k, {}).items():
                f['spaces'].setdefault(i, n)
    return sorted((f for f in by.values() if f['slug'] and len(f['spaces']) >= MIN_FUNDER), key=lambda f: f['name'].lower())


def gift(x, names):
    """The sentence of the space's own funding line that names the funder."""
    low = [n.lower() for n in names if len(n) > 2]
    for s in SENTENCE.split(x.get('funding') or ''):
        if any(re.search(r'(?<!\w)' + re.escape(n) + r'(?!\w)', s.lower()) for n in low):
            return s.strip()
    return ''


def funder_page(f, recs):
    name, pr, o_ = f['name'], f['profile'], f['office']
    canon = f'{SITE}/funders/{f["slug"]}.html'
    n = len(f['spaces'])
    title = titled(f'{name}: which museums does it fund?')
    desc = clip(f'The records of {n} museums and art spaces name {name} as a funder. {pr["what"]}')
    org = {'@type': 'Organization', 'name': name}
    if url_ok(pr.get('site')):
        org['url'] = pr['site']
    where = ', '.join(p for p in (o_.get('c'), o_.get('co')) if p)
    if where:
        org['address'] = {k: v for k, v in (('@type', 'PostalAddress'), ('addressLocality', o_.get('c')), ('addressCountry', o_.get('co'))) if v}
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'WebPage', 'name': title, 'description': desc,
                                          'url': canon, 'about': org, 'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': SITE + '/'},
                                          'breadcrumb': crumbs(('Funders', f'{SITE}/funders/'), (name, canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the funder</a>\n')
    o.append(bar(('Spaces', '../spaces/'), ('Funders', './')))
    o.append('  <main id="main">\n')
    o.append(f'    <h1>{escape(name)}: which museums does it fund?</h1>\n')
    if where:
        o.append(f'    <p class="meta">{escape(where)}</p>\n')
    o.append(f'    <p class="lead">{escape(pr["what"])}</p>\n')
    o.append(f'    <a class="open" href="../?funder={quote(f["key"], safe="")}">Open {escape(name)} on the globe</a>\n')
    if pr.get('money'):
        o.append(f'    <h2>Where its money comes from</h2>\n    <p>{escape(pr["money"])}</p>\n')
    if pr.get('arts'):
        o.append(f'    <h2>In the arts</h2>\n    <p>{escape(pr["arts"])}</p>\n')
    o.append(f'    <h2>{n} museums and art spaces whose records name it as a funder</h2>\n    <ul class="plain">')
    for x, sl in sorted((recs[i] for i in f['spaces']), key=lambda r: r[0]['name'].lower()):
        g = gift(x, [name, f['spaces'][x['id']]])
        o.append(f'<li><a href="../spaces/{sl}.html">{escape(x["name"])}</a>, {escape(place(x))}{". " + shown(g) if g else ""}</li>')
    o.append('</ul>\n')
    facts = [a for a in pr.get('facts') or [] if isinstance(a, dict) and a.get('t') and url_ok(a.get('s'))]
    if facts:
        o.append('    <h2>On record</h2>\n    <ul class="plain">'
                 + ''.join(f'<li>{escape(a["t"])} {link(a["s"], "Source")}</li>' for a in facts) + '</ul>\n')
    srcs = [u for u in pr.get('src') or [] if url_ok(u)]
    if srcs:
        o.append('    <h2>Sources</h2>\n    <ul class="src">' + ''.join(f'<li>{link(u)}</li>' for u in srcs) + '</ul>\n')
    if url_ok(pr.get('site')):
        o.append(f'    <p class="meta">Website: {link(pr["site"])}</p>\n')
    o.append('  </main>\n</body>\n</html>\n')
    return ''.join(o)


def funder_index(funders):
    title = titled('Who funds museums? Funders of the arts')
    desc = f'{len(funders):,} public bodies, foundations and companies that fund museums and art spaces, each with where its money comes from and the spaces whose records name it.'
    canon = f'{SITE}/funders/'
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc,
                                          'url': canon, 'breadcrumb': crumbs(('Funders', canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(('Spaces', '../spaces/'), ('Funders', None)))
    o.append(f'  <main id="main">\n    <h1>Who funds museums and art spaces: the funders</h1>\n    <p>{escape(desc)}</p>\n')
    for k, label in KINDS:
        fs = [f for f in funders if f['kind'] == k]
        if fs:
            o.append(f'    <section class="country"><h2>{label}</h2><ul class="records">'
                     + ''.join(f'<li><a href="{f["slug"]}.html">{escape(f["name"])}</a> <span class="meta">{len(f["spaces"])}</span></li>' for f in fs)
                     + '</ul></section>\n')
    o.append('  </main>\n</body>\n</html>\n')
    return ''.join(o)


def country_page(c, sl, rows):
    of = THE.get(c, c)
    canon = f'{SITE}/countries/{sl}.html'
    title = titled(f'Who funds museums in {of}?')
    desc = f'{len(rows)} museums, galleries and art spaces in {of}, each with who funds it and the sources.'
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc,
                                          'url': canon, 'about': {'@type': 'Country', 'name': c},
                                          'breadcrumb': crumbs(('Spaces', f'{SITE}/spaces/'), (c, canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(('Spaces', '../spaces/'), ('Funders', '../funders/'), (c, None)))
    o.append(f'  <main id="main">\n    <h1>Who funds museums in {escape(of)}?</h1>\n    <p>{escape(desc)}</p>\n    <ul class="plain list">')
    for x, s in sorted(rows, key=lambda r: r[0]['name'].lower()):
        city = f', {escape(x["city"])}' if x.get('city') else ''
        o.append(f'<li><a href="../spaces/{s}.html">{escape(x["name"])}</a>{city}. {shown(x.get("funding") or "")}</li>\n')
    o.append('</ul>\n  </main>\n</body>\n</html>\n')
    return ''.join(o)


def missing_page():
    page = head(f'Page not found – {NAME}', 'This address does not exist.', f'{SITE}/404.html', 0, '  <meta name="robots" content="noindex">\n')
    # Served at any depth, so its own addresses start at the root.
    page = page.replace('="assets/', '="/assets/').replace(f'  <link rel="canonical" href="{SITE}/404.html">\n', '')
    return (page + f'<body>\n  <nav class="bar" aria-label="Atlas"><a href="/">{NAME}</a><a href="/spaces/">Spaces</a><a href="/funders/">Funders</a></nav>\n'
            '  <main id="main">\n    <h1>Page not found</h1>\n    <p>The list of <a href="/spaces/">spaces</a> has every record.</p>\n  </main>\n</body>\n</html>\n')


def index_page(rows, countries=()):
    by = defaultdict(list)
    for x, sl in rows:
        by[x.get('country') or 'Elsewhere'].append((x, sl))
    title = f'Who funds {len(rows):,} museums and art spaces – {NAME}'
    desc = (f'Space by space: {len(rows):,} museums, galleries and art spaces in '
            f'{len(by)} countries, each with who funds it and the sources.')
    canon = f'{SITE}/spaces/'
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage',
                                          'name': title, 'description': desc, 'url': canon}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(('Spaces', None), ('Funders', '../funders/')))
    o.append('  <main id="main">\n')
    o.append(f'    <h1>Who funds museums and art spaces</h1>\n')
    o.append(f'    <p>{escape(desc)}</p>\n')
    for c in sorted(by, key=lambda c: (c == 'Elsewhere', c.lower())):
        h = f'<a href="../countries/{countries[c]}.html">{escape(c)}</a>' if c in countries else escape(c)
        o.append(f'    <section class="country"><h2>{h}</h2><ul class="records">')
        for x, sl in sorted(by[c], key=lambda r: r[0]['name'].lower()):
            city = f' <span class="meta">{escape(x["city"])}</span>' if x.get('city') else ''
            o.append(f'<li><a href="{sl}.html">{escape(x["name"])}</a>{city}</li>')
        o.append('</ul></section>\n')
    o.append('  </main>\n</body>\n</html>\n')
    return ''.join(o)


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / '_site')
    data = json.loads(SRC.read_text())
    sp = out / 'spaces'
    sp.mkdir(parents=True, exist_ok=True)
    seen, rows, urls, pages = set(), [], [], []
    for x in sorted(data, key=lambda r: r['id']):
        sl = base = slug(x)
        n = 2
        while sl in seen:
            sl, n = f'{base}-{n}', n + 1
        seen.add(sl)
        rows.append((x, sl))

    recs = {x['id']: (x, sl) for x, sl in rows}
    by_country, by_city = defaultdict(list), defaultdict(list)
    for r in rows:
        by_country[r[0].get('country')].append(r)
        by_city[(r[0].get('city'), r[0].get('country'))].append(r)
    countries = {c: slug_of(c) for c, rs in by_country.items() if c and len(rs) >= MIN_COUNTRY}
    if len(set(countries.values())) != len(countries):
        sys.exit('two countries share an address in countries/')
    funders = read_funders(data)
    funders_of = defaultdict(list)
    for f in sorted(funders, key=lambda f: -len(f['spaces'])):
        for i in f['spaces']:
            funders_of[i].append(f)

    def neighbours(r, n=6):
        """The next spaces in the same city, else in the country, going round, so every page is linked from others."""
        for group in (by_city[(r[0].get('city'), r[0].get('country'))], by_country[r[0].get('country')]):
            if len(group) > 1:
                at = group.index(r)
                return [group[(at + k) % len(group)] for k in range(1, min(n, len(group) - 1) + 1)]
        return []

    for x, sl in rows:
        html, mod = space_page(x, sl, funders_of[x['id']], neighbours((x, sl)), countries.get(x.get('country')))
        (sp / f'{sl}.html').write_text(html)
        urls.append((f'{SITE}/spaces/{sl}.html', mod))
    (sp / 'index.html').write_text(index_page(rows, countries))
    for name in ('funders', 'countries'):
        (out / name).mkdir(exist_ok=True)
    for f in funders:
        (out / 'funders' / f'{f["slug"]}.html').write_text(funder_page(f, recs))
        pages.append(f'{SITE}/funders/{f["slug"]}.html')
    (out / 'funders' / 'index.html').write_text(funder_index(funders))
    for c, csl in sorted(countries.items()):
        (out / 'countries' / f'{csl}.html').write_text(country_page(c, csl, by_country[c]))
        pages.append(f'{SITE}/countries/{csl}.html')
    (out / '404.html').write_text(missing_page())
    for page in out.glob('*.html'):
        t = page.read_text()
        new = COUNT.sub(f'{len(rows):,}', t)
        if new != t:
            page.write_text(new)
    # A record folded into another keeps its old address: a page that sends the visitor to the one that stays.
    for x, sl in rows:
        for old in map(lambda i: slug({'id': i}), x.get('former_ids') or []):
            if old in seen:
                continue
            seen.add(old)
            (sp / f'{old}.html').write_text(
                f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n<title>{escape(x["name"])}</title>\n'
                f'<meta http-equiv="refresh" content="0; url={sl}.html">\n<link rel="canonical" href="{SITE}/spaces/{sl}.html">\n'
                f'</head>\n<body><p><a href="{sl}.html">{escape(x["name"])}</a></p></body>\n</html>\n')

    base = re.findall(r'<loc>([^<]+)</loc>', BASE_SITEMAP.read_text())
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in base + [f'{SITE}/spaces/', f'{SITE}/funders/'] + pages:
        lines.append(f'  <url><loc>{escape(u)}</loc></url>')
    for u, mod in urls:
        lm = f'<lastmod>{mod}</lastmod>' if mod else ''
        lines.append(f'  <url><loc>{escape(u)}</loc>{lm}</url>')
    lines.append('</urlset>')
    (out / 'sitemap.xml').write_text('\n'.join(lines) + '\n')
    print(f'{len(rows)} space, {len(funders)} funder and {len(countries)} country pages, and sitemap.xml '
          f'({len(base) + 2 + len(pages) + len(urls)} URLs) in {out}')


if __name__ == '__main__':
    main()
