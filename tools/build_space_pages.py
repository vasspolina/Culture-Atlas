#!/usr/bin/env python3
"""Build one static HTML page per space, an index of them, and the full sitemap, for search engines.

The globe (index.html) draws every space from JavaScript, so a search engine sees one page and none of the 2,116
records. This writes, under the output folder:
    spaces/<slug>.html   one page per record: "Who funds <name>?", the funding lines, flags, press and sources
    spaces/index.html    every space by country, linking to its page
    sitemap.xml          the static pages listed in the repository's sitemap.xml, then every space page
Every line on a page is text from institutions.json, unchanged. Each page links back to the space on the globe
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
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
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
    .country{margin-top:var(--L)}
    .records{columns:16em;column-gap:24px;margin:0;padding:0;list-style:none}
    .records li{break-inside:avoid;font-size:var(--fs-s);max-width:none;padding:2px 0}
"""
THEME = ('<script>(function(){var t=null;try{t=localStorage.getItem("atlas-theme")}catch(e){}'
         'if(t!=="light"&&t!=="dark")t=(window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)?"dark":"light";'
         'document.documentElement.setAttribute("data-theme",t)})()</script>')


def slug(x):
    s = unicodedata.normalize('NFKD', x['id']).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-') or 'space'


def place(x):
    return ', '.join(p for p in (x.get('city'), x.get('country')) if p)


def clip(s, n=158):
    s = re.sub(r'\s+', ' ', s or '').strip()
    if len(s) <= n:
        return s
    return s[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'


def url_ok(u):
    return isinstance(u, str) and re.match(r'^https?://', u)


def link(u, text=None):
    return f'<a href="{escape(u)}" rel="nofollow noopener">{escape(text or u)}</a>'


# A "Unverified:" label before a claim is not shown (user, 3 Nov 2026): the words after it stay, opening with a capital.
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


def space_page(x, sl):
    d = x.get('details') or {}
    name = x['name']
    where = place(x)
    canon = f'{SITE}/spaces/{sl}.html'
    verdict = d.get('funding_verdict') or ''
    bottom = d.get('bottom_line') or ''
    title = f'Who funds {name}? Funding and sources – {NAME}'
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
               'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': [
                   {'@type': 'ListItem', 'position': 1, 'name': NAME, 'item': SITE + '/'},
                   {'@type': 'ListItem', 'position': 2, 'name': 'Spaces', 'item': SITE + '/spaces/'},
                   {'@type': 'ListItem', 'position': 3, 'name': name, 'item': canon}]}}
    retrieved = d.get('retrieved') or x.get('research_retrieved')
    if isinstance(retrieved, str) and DATE.match(retrieved):
        page_ld['dateModified'] = retrieved

    o = [head(title, desc, canon, 1, ld(page_ld))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the record</a>\n')
    o.append(f'  <div class="bar" role="banner"><a href="../">{NAME}</a><a href="./">Spaces</a></div>\n')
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

    fund = strings(d.get('funding'))
    if fund or x.get('funding'):
        o.append('    <h2>Funding</h2>\n')
        if fund:
            o.append('    <ul class="plain">' + ''.join(f'<li>{shown(s)}</li>' for s in fund) + '</ul>\n')
        else:
            o.append(f'    <p>{shown(x["funding"])}</p>\n')
    if x.get('finances_note'):
        o.append(f'    <p>{shown(x["finances_note"])}</p>\n')

    # A heading with no point under it is a row that says nothing, and is left out with the rest of the empty rows.
    rfs = [r for r in d.get('red_flags') or [] if isinstance(r, dict) and r.get('heading') and strings(r.get('points'))]
    if rfs:
        o.append('    <h2>Concerns</h2>\n')
        for r in rfs:
            o.append(f'    <h3>{shown(r["heading"])}</h3>\n')
            o.append('    <ul class="plain">' + ''.join(f'<li>{shown(s)}</li>' for s in strings(r.get('points'))) + '</ul>\n')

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
    if isinstance(retrieved, str) and DATE.match(retrieved):
        o.append(f'    <p class="meta">Research retrieved {escape(retrieved)}.</p>\n')
    if url_ok(x.get('website')):
        o.append(f'    <p class="meta">Website: {link(x["website"])}</p>\n')
    o.append(f'    <a class="open" href="../?space={quote(x["id"])}">Open {escape(name)} on the globe</a>\n')
    o.append('  </main>\n</body>\n</html>\n')
    return ''.join(o), retrieved if isinstance(retrieved, str) and DATE.match(retrieved) else None


def index_page(rows):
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
    o.append(f'  <div class="bar" role="banner"><a href="../">{NAME}</a><span>Spaces</span></div>\n')
    o.append('  <main id="main">\n')
    o.append(f'    <h1>Who funds museums and art spaces</h1>\n')
    o.append(f'    <p>{escape(desc)}</p>\n')
    for c in sorted(by, key=lambda c: (c == 'Elsewhere', c.lower())):
        o.append(f'    <section class="country"><h2>{escape(c)}</h2><ul class="records">')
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
    seen, rows, urls = set(), [], []
    for x in sorted(data, key=lambda r: r['id']):
        sl = base = slug(x)
        n = 2
        while sl in seen:
            sl, n = f'{base}-{n}', n + 1
        seen.add(sl)
        html, mod = space_page(x, sl)
        (sp / f'{sl}.html').write_text(html)
        rows.append((x, sl))
        urls.append((f'{SITE}/spaces/{sl}.html', mod))
    (sp / 'index.html').write_text(index_page(rows))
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
    for u in base + [f'{SITE}/spaces/']:
        lines.append(f'  <url><loc>{escape(u)}</loc></url>')
    for u, mod in urls:
        lm = f'<lastmod>{mod}</lastmod>' if mod else ''
        lines.append(f'  <url><loc>{escape(u)}</loc>{lm}</url>')
    lines.append('</urlset>')
    (out / 'sitemap.xml').write_text('\n'.join(lines) + '\n')
    print(f'{len(rows)} space pages, spaces/index.html and sitemap.xml ({len(base) + 1 + len(urls)} URLs) in {out}')


if __name__ == '__main__':
    main()
