#!/usr/bin/env python3
"""Build the static pages search engines read: one per space, funder, country, city and topic, and the full sitemap.

The globe (index.html) draws every space from JavaScript, so a search engine sees one page and none of the records.
This writes, under the output folder:
    spaces/<slug>.html     one page per record: "Who funds <name>?", the funding lines, flags, press and sources
    spaces/index.html      every space by country, linking to its page
    funders/<slug>.html    one page per funder with a researched profile and two or more spaces: "<name>: which museums does it fund?"
    funders/index.html     those funders by kind
    countries/<slug>.html  one page per country with five or more spaces, each space with its funding line
    countries/index.html   those countries by the number of spaces
    cities/<slug>.html     one page per city with five or more spaces, and cities/index.html
    topics/<slug>.html     one page per flag in TOPICS (fossil fuels, tobacco, protests, ...), each space with the sentence of its
                           own record that names the subject; a record with no such sentence is left off the page
    studies/<slug>.html    one page per study in assets/studies.json (studies.html draws them all from JavaScript); the MoMA study
                           has moma-money-map.html already
    llms.txt               the site in brief for AI assistants that read it
    page-hashes.json       a hash per page, so tools/indexnow.py can tell which pages a deploy changed
    404.html               the page GitHub Pages serves for an address that does not exist
    sitemap.xml            the static pages listed in the repository's sitemap.xml, then every page above
It also writes the number of spaces into the copied static pages, where they state it (COUNT below), and the list of studies
into the copied studies.html.

Funders come from assets/hq.json (names), assets/funder-profiles.json (who they are, with sources) and
assets/money-maps.json (which records name them), the same files the globe's funder pages read. A person who gives in
their own name gets no page: these pages are for organisations.
Every line on a page is text from those files, unchanged. Each page links back to the space on the globe
(index.html?space=<id>, assets/permalinks.js). Nothing in institutions.json is changed.

The deploy runs it into _site after the other files are copied. To look at the pages locally:
    python3 tools/build_space_pages.py preview-site     (then serve preview-site/ next to a copy of assets/)
Usage: python3 tools/build_space_pages.py [out_dir]       (default: _site)
"""
import hashlib
import json
import re
import sys
import unicodedata
from collections import defaultdict
from functools import lru_cache
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'institutions.json'
BASE_SITEMAP = ROOT / 'sitemap.xml'
SITE = 'https://leavingitonthetable.com'
NAME = 'Leaving it on the table'
# Who publishes the pages, as index.html states it (the node with this @id); every page's structured data points at it.
PUBLISHER = {'@type': 'Organization', '@id': SITE + '/#publisher', 'name': NAME, 'url': SITE + '/',
             'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/icons/icon-512.png', 'width': 512, 'height': 512}}
WEBSITE = {'@type': 'WebSite', '@id': SITE + '/#site', 'name': NAME, 'url': SITE + '/', 'publisher': {'@id': SITE + '/#publisher'}}
FLAG_SAME = {'sponsor dropped': 'Sponsor dropped under pressure', 'forced labour': 'Forced or exploited labour'}
DATE = re.compile(r'^(\d{4}-\d{2}-\d{2})[a-z]?$')   # a second batch of one day is written 2026-12-26b
MIN_COUNTRY, MIN_FUNDER, MIN_CITY = 5, 2, 5
KINDS = [('gov', 'Public funders'), ('found', 'Foundations'), ('corp', 'Companies and sponsors'), ('priv', 'Private funders')]
# "Who funds museums in the UK?"
THE = {'UK': 'the UK', 'USA': 'the USA', 'UAE': 'the UAE', 'Netherlands': 'the Netherlands', 'Philippines': 'the Philippines',
       'Bahamas': 'the Bahamas', 'Maldives': 'the Maldives', 'Gambia': 'the Gambia', 'Czech Republic': 'the Czech Republic',
       'Dominican Republic': 'the Dominican Republic', 'United Arab Emirates': 'the United Arab Emirates'}
# "Who funds the National Museum of Denmark?": an English name built on a common noun takes the article. One that opens on
# an acronym or a number (MGLC, GES-2) does not, nor does one in another language (Statens Museum for Kunst).
ARTICLE = re.compile(r"(?!The |Statens )(?!\S*(?:[A-Z]{2}|\d))(?:[^\W\d_][\w.&'-]* )*(?:Museums?|Gallery|Institute|Academy|Library|Cent(?:re|er)) (?:of|for) "
                     r'|(?:National|Royal) (?:Gallery|Museum|Library|Academy|Theatre|Portrait Gallery)(?: \(|$)')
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
SECTIONS = [('Spaces', 'spaces'), ('Funders', 'funders'), ('Countries', 'countries'), ('Cities', 'cities'), ('Topics', 'topics')]
ICON = re.search(r'<link rel="icon" type="image/svg\+xml" href="([^"]+)"', (ROOT / 'index.html').read_text()).group(1)
# The release number on the atlas's own CSS links (index.html), so a visitor never keeps an old copy of the CSS.
# What the share card shows.
CARD_ALT = 'A world map with a dot for each cultural institution in the atlas'
VER = re.search(r'assets/sheet\.css\?v=(\d+)', (ROOT / 'index.html').read_text()).group(1)

# The flags that get a page: flag -> (address, heading, what the flag says, the words that show a sentence is about it).
# What a flag says follows FLAG_SAYS in index.html. Left out on purpose: "Epstein-linked" (some links are to the venue
# only; studies.html tells them case by case), "Campaigned name" (says too little alone) and flags with a handful of records.
TOPICS = {
    'Fossil fuels': ('fossil-fuels', 'Museums and fossil fuel sponsorship', 'a funder or sponsor in the fossil fuel industry',
                     r'oil|gas|fossil|petrol\w*|petroleum|coal|BP|Shell|Chevron|Exxon\w*|TotalEnergies|Equinor|Eni|Repsol|Petrobras|Gazprom|fuels?|refin\w+'),
    'Tobacco': ('tobacco', 'Museums and tobacco money', 'a funder or sponsor in the tobacco industry', r'tobacco|cigar\w*|smok\w+'),
    'Gambling': ('gambling', 'Museums and gambling money', 'a funder or sponsor in gambling', r'gambling|casinos?|(?<!National )(?<!national )lotter\w+|betting|gaming'),
    'Arms and defence': ('arms-and-defence', 'Museums and arms industry money', 'a funder or sponsor in the arms and defence industry',
                         r'arms|defen[cs]e|weapons?|missiles?|military|munitions?'),
    'Opioids': ('opioids', 'Museums and opioid money', 'a funder tied to opioid makers', r'opioids?|Sacklers?|Purdue|OxyContin'),
    'Sanctions': ('sanctions', 'Museums and sanctions', 'a link to sanctions', r'sanction\w*'),
    'Gulf state body': ('gulf-states', 'Museums and Gulf state money', 'funding or patronage from a Gulf state body',
                        r'Qatar\w*|Saudi\w*|Emirat\w*|Abu Dhabi|Dubai|Sharjah|Gulf|UAE|Kuwait\w*|Bahrain\w*|Oman\w*'),
    'Forced or exploited labour': ('forced-labour', 'Museums and forced labour', 'a funder tied to forced or exploited labour',
                                   r'labou?r|forced|slave\w*'),
    'Mining disaster': ('mining-disasters', 'Museums and mining disasters', 'a funder tied to a mining disaster', r'dams?|Samarco|Vale|BHP|mining'),
    'Protest or boycott': ('protests-and-boycotts', 'Museum protests and boycotts', 'a protest or boycott',
                           r'protest\w*|boycott\w*|petition\w*|open letter|strikes?|occupied|occupation'),
    'Sponsor dropped under pressure': ('dropped-sponsors', 'Museums pressed to drop a sponsor', 'pressure to drop a sponsor',
                                       r'dropped|(?:ended|refused|removed)(?=.*\b(?:sponsor\w*|BP|Shell|Sackler|partner\w*|gifts?|name)\b)'),
    'State censorship or punishment': ('censorship', 'Censorship, cancelled shows and dismissals at museums', 'censorship, a cancelled show or a dismissal',
                                       r'censor\w*|banned|dismissed|cancel\w+|arrest\w*|jail\w*|prosecut\w*'
                                       r'|removed(?=.*\b(?:director|president|works?|paintings?|exhibit\w*|show|film|mention|reference|statement)\b)'),
}
# Study key -> (address, heading of its page). A study not listed here takes its key and its own title.
STUDIES = {
    'epstein': ('epstein', "Jeffrey Epstein's ties to museums and the arts"),
    'dn': ('democracy-now', 'What Democracy Now! reported about museums and their funders'),
    'bellingcat': ('bellingcat', 'What Bellingcat found about museums and their funders'),
    'rouanet': ('rouanet-law', "Brazil's Rouanet Law: how tax breaks shape art sponsorship"),
    'network': ('shared-funders', 'Who connects the museums: funders and trustees they share'),
    'community': ('community-museums', 'How small, community-led museums are funded'),
    'records': ('published-accounts', 'Do museums publish their accounts and funders?'),
    'critique': ('artists-on-museum-money', 'What artists and critics say about museum funding'),
    'teargas': ('kanders-whitney-biennial', 'Warren Kanders, tear gas and the 2019 Whitney Biennial'),
    'wikileaks': ('wikileaks', 'What WikiLeaks shows about museums and their funders'),
    'cronyism': ('cronyism', 'Cronyism and favouritism in who runs museums'),
}
STUDY_PAGE = {'moma': 'moma-money-map.html'}   # studies whose page is somewhere else
FIGURES = [('income', 'Income'), ('expenditure', 'Spending'), ('public', 'Public money'), ('private', 'Private gifts and grants'),
           ('sponsorship', 'Sponsorship'), ('earned', 'Earned income'), ('net_assets', 'Net assets, what it owns less what it owes')]
# A full stop that ends an abbreviation or an initial, not a sentence: "Chr. Augustinus", "Hermann F. Reemtsma".
ABBR = re.compile(r'(?:\b(?:Chr|Dr|Mr|Mrs|Ms|St|Sr|Jr|No|Inc|Ltd|Co|vs|Prof)|\b[A-Z])\.$')
MUSEUM = re.compile(r'mus[eé]|muze|müze|pinaco|博物|美術館|美术馆', re.I)
# Under every page: who publishes it and where a correction goes (legal.html has both).
FOOT = (f'  <footer class="foot"><p>Published by {NAME}, an independent, non-commercial research project. '
        '<a href="../legal.html#who">Who runs the site</a>. '
        '<a href="../legal.html#corrections">Corrections and removals</a>.</p></footer>\n')
STYLE = """
    body{height:auto;overflow:auto;font:400 var(--fs-m)/var(--lh) var(--sans);font-feature-settings:"ss04","tnum"}
    .skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:8px;background:var(--paper);padding:4px 8px;outline:2px solid var(--focus)}
    .bar{display:flex;align-items:stretch;flex-wrap:wrap;border-bottom:1px solid var(--line);min-height:var(--bar)}
    .bar a,.bar span{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;font:400 var(--fs-l)/1 var(--sans);border-right:1px solid var(--line)}
    /* The box or the rule already shows these are links. */
    .bar a,.flags a,.open{text-decoration:none!important}
    /* On a phone the steps wrap: each row fills the width, with a rule under it. */
    @media (max-width:48em){.bar{overflow:hidden;border-bottom:0}.bar a,.bar span{flex:1 0 auto;margin-right:-1px;border-bottom:1px solid var(--line)}}
    .bar a:hover{background:var(--ink);color:var(--paper)}
    main{padding:var(--L) 16px calc(var(--L) * 3);max-width:72em}
    h1{font:400 var(--fs-l)/1.15 var(--sans);margin:0 0 var(--H);text-wrap:balance}
    h2{font:400 var(--fs-s)/var(--lh) var(--sans);margin:var(--L) 0 var(--H);padding-bottom:4px;border-bottom:1px solid var(--line);max-width:34em}
    h3{font:400 var(--fs-m)/var(--lh) var(--sans);margin:var(--H) 0 4px}
    p,li{max-width:34em;text-wrap:pretty}
    .foot{border-top:1px solid var(--line);padding:var(--H) 16px var(--L);font-size:var(--fs-s)}
    p+p{margin-top:var(--H)}
    .meta,.src{font-size:var(--fs-s);line-height:var(--lh)}
    .lead{font-size:var(--fs-l);line-height:1.3;max-width:28em;margin:var(--H) 0 0}
    ul.plain{margin:0;padding:0 0 0 1.2em}
    ul.plain li+li{margin-top:4px}
    ul.src{margin:0;padding:0 0 0 1.2em;overflow-wrap:anywhere}
    .flags{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:var(--H) 0 0;padding:0}
    .flags li{border:1px solid var(--line);border-radius:999px;padding:2px 10px;font-size:var(--fs-s)}
    .flags+p{margin-top:var(--H)}
    /* The sheet squares every corner with !important inside its layer; the pills' radius (.open, .flags li) is set in a layer declared before it (head()). */
    .open{display:inline-block;margin-top:var(--L);padding:6px 12px;border:1px solid var(--line);border-radius:999px;text-decoration:none}
    .open:hover{background:var(--ink);color:var(--paper)}
    a:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
    ul.list{margin-top:var(--L)}.list li{max-width:52em}
    .country{margin-top:var(--L)}
    .records{columns:16em;column-gap:24px;margin:0;padding:0;list-style:none}
    p+ul.records{margin-top:var(--L)}
    .records li{break-inside:avoid;font-size:var(--fs-s);max-width:none;padding:2px 0}
"""
STUDY_STYLE = """  <style>
    .scroll{overflow-x:auto}.scroll:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
    table{border-collapse:collapse;width:100%;min-width:48em;font-size:var(--fs-s);line-height:var(--lh)}
    th,td{text-align:left;vertical-align:top;padding:6px 12px 6px 0;border-bottom:1px solid var(--line)}
    th{font-weight:400;border-bottom:1px solid var(--ink)}
    td:first-child{min-width:10em}td:last-child{min-width:9em}td a[rel]{overflow-wrap:anywhere}
    ol.plain{margin:0;padding:0 0 0 1.2em}ol.plain li+li{margin-top:4px}
    /* On a phone each row is a block, its cells one under another with their column's name. */
    @media (max-width:48em){
      table,td:last-child{min-width:0}table,tbody,tr,td{display:block}thead{display:none}
      tr{padding:var(--H) 0;border-bottom:1px solid var(--line)}
      td{padding:2px 0;border:0}td:empty{display:none}
      td:not(:first-child)::before{content:attr(data-h) ": ";color:var(--meta,inherit)}
    }
  </style>
"""
STUDY_LIST = '<ol id="toc"></ol>'   # studies.html's empty list
THEME = ('<script>(function(){var t=null;try{t=localStorage.getItem("atlas-theme")}catch(e){}'
         'if(t!=="light"&&t!=="dark")t=(window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)?"dark":"light";'
         'document.documentElement.setAttribute("data-theme",t)})()</script>')


def slug(x):
    return slug_of(x['id']) or 'space'


def the(name):
    return f'the {name}' if ARTICLE.match(name) else name


def plain_verdict(x, verdict):
    """The verdict without the space's own name in front, which the heading above it has just said."""
    head_, sep, rest = verdict.partition(': ')
    names = [x['name'], *strings(x.get('aliases'))]
    names += [re.sub(r'\s*\([^)]*\)', '', n) for n in names] + re.findall(r'\(([^)]+)\)', x['name'])
    if not sep or not rest.strip() or head_.strip().lower() not in {n.strip().lower() for n in names}:
        return verdict
    return rest[0].upper() + rest[1:]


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


def sentences(text):
    out = []
    for s in SENTENCE.split(text or ''):
        if out and ABBR.search(out[-1]):
            out[-1] += ' ' + s
        else:
            out.append(s)
    return [s.strip() for s in out if s.strip()]


def figure(n):
    return f'{round(n):,}'


# A "Unverified:" label before a claim is not shown: the words after it stay, opening with a capital.
# The same rule as proseUnlabel in index.html, applied once to the records as they are read, so every page built
# from them follows it; tests/record-rules.test.mjs holds the atlas and these pages to it.
UNVERIFIED = re.compile(r'(^|[.!?…:]["”’\')\]]?\s+)Unverified:\s*(\S)')


def unlabel(v):
    if isinstance(v, str):
        return UNVERIFIED.sub(lambda m: m.group(1) + m.group(2).upper(), v)
    if isinstance(v, list):
        return [unlabel(i) for i in v]
    if isinstance(v, dict):
        return {k: unlabel(i) for k, i in v.items()}
    return v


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
  <meta property="og:image:alt" content="{CARD_ALT}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="robots" content="max-image-preview:large, max-snippet:-1">
  <link rel="icon" type="image/svg+xml" href="{ICON}">
  <style>@layer first{{.open,.flags li{{border-radius:999px!important}}}}</style>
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


def space_page(x, sl, funders=(), near=(), country=None, city=None, studies=()):
    d = x.get('details') or {}
    name = x['name']
    where = place(x)
    canon = f'{SITE}/spaces/{sl}.html'
    verdict = d.get('funding_verdict') or ''
    bottom = d.get('bottom_line') or ''
    # "moma donors", "tate sponsors": the title says so where the record does.
    told = ' '.join([x.get('funding') or '', verdict, *strings(d.get('funding'))])
    donors, sponsors = re.search(r'\bdon(?:ors?|ations?)\b', told, re.I), re.search(r'\bsponsor', told, re.I)
    title = titled(f'Who funds {the(name)}?', ' Donors and sponsors' if donors and sponsors else ' Donors and funding' if donors
                   else ' Sponsors and funding' if sponsors else ' Funding and sources')
    desc = clip(bottom or verdict or x.get('funding') or f'Who funds {name}, {where}, with the sources.')
    flags = []
    for f in x.get('flags') or []:
        f = FLAG_SAME.get(f, f)
        if f not in flags:
            flags.append(f)

    rfs = [r for r in d.get('red_flags') or [] if isinstance(r, dict) and r.get('heading')]
    # Why the record is flagged, where no concern further down tells it: said under the flags, or on its own without any.
    why = (x.get('why_flagged') or '').strip()
    if rfs or why == (x.get('funding') or '').strip():
        why = ''

    org = {'@type': 'Museum' if MUSEUM.search(name) else 'Organization', 'name': name}
    if url_ok(x.get('website')):
        org['url'] = x['website']
    if x.get('aliases'):
        org['alternateName'] = [a for a in x['aliases'] if isinstance(a, str)][:8]
    if x.get('address') or where:
        org['address'] = {'@type': 'PostalAddress', 'streetAddress': x.get('address') or None,
                          'addressLocality': x.get('city') or None, 'addressCountry': x.get('country') or None}
        org['address'] = {k: v for k, v in org['address'].items() if v}
    if x.get('lat') and x.get('lon'):
        geo = {'@type': 'GeoCoordinates', 'latitude': x['lat'], 'longitude': x['lon']}
        if org['@type'] == 'Museum':
            org['geo'] = geo
        else:
            org['location'] = {'@type': 'Place', 'name': name, 'geo': geo}
    # A museum is a place in schema.org, and a place has no founding date.
    if x.get('year_founded') and org['@type'] == 'Organization':
        org['foundingDate'] = str(x['year_founded'])
    page_ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': title, 'description': desc,
               'url': canon, 'about': org, 'isPartOf': WEBSITE,
               'breadcrumb': crumbs(('Spaces', f'{SITE}/spaces/'),
                                    *([(x['country'], f'{SITE}/countries/{country}.html')] if country else []),
                                    *([(x['city'], f'{SITE}/cities/{city}.html')] if city else []), (name, canon))}
    # The later of the two: a record can be added to after its details were researched.
    retrieved = max(filter(None, (day(d.get('retrieved')), day(x.get('research_retrieved')))), default=None)
    if retrieved:
        page_ld['dateModified'] = retrieved

    o = [head(title, desc, canon, 1, ld(page_ld))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the record</a>\n')
    o.append(bar(('Spaces', './'), ('Funders', '../funders/'), *([(x['country'], f'../countries/{country}.html')] if country else []),
                 *([(x['city'], f'../cities/{city}.html')] if city else [])))
    o.append('  <main id="main">\n')
    o.append(f'    <h1>Who funds {escape(the(name))}?</h1>\n')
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
        o.append(f'    <p class="lead">{escape(plain_verdict(x, verdict))}</p>\n')
    if flags:
        o.append('    <ul class="flags" aria-label="Flags">' + ''.join(
            f'<li><a href="../topics/{TOPICS[f][0]}.html">{escape(f)}</a></li>' if f in TOPICS and on_topic(x, f) else f'<li>{escape(f)}</li>' for f in flags) + '</ul>\n')
        if why:
            o.append(f'    <p>{escape(why)}</p>\n')
    o.append(f'    <a class="open" href="../?space={quote(x["id"])}">Open on the globe</a>\n')

    if bottom:
        o.append('    <h2>In short</h2>\n')
        o.append(f'    <p>{escape(bottom)}</p>\n')

    about = strings(d.get('overview'))
    if about:
        o.append('    <h2>About</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li>{escape(s)}</li>' for s in about) + '</ul>\n')

    fund = strings(d.get('funding'))
    if fund or x.get('funding'):
        o.append('    <h2>Funding</h2>\n')
        if fund:
            o.append('    <ul class="plain">' + ''.join(f'<li>{escape(s)}</li>' for s in fund) + '</ul>\n')
        else:
            o.append(f'    <p>{escape(x["funding"])}</p>\n')
    if x.get('finances_note'):
        o.append(f'    <p>{escape(x["finances_note"])}</p>\n')

    fin, sc = x.get('finance') or {}, x.get('scale') or {}
    rows = [(label, fin[k]) for k, label in FIGURES if isinstance(fin.get(k), (int, float)) and fin[k]]
    if rows and fin.get('currency'):
        o.append(f'    <h2>Finances, {escape(str(fin["fy"]))}</h2>\n    <ul class="plain">')
        o.append(''.join(f'<li>{label}: {escape(fin["currency"])} {figure(v)}</li>' for label, v in rows))
        if url_ok(fin.get('url')):
            o.append(f'<li>From {link(fin["url"], "the " + fin["source_kind"] if fin["source_kind"][:1].islower() else fin["source_kind"])}</li>')
        o.append('</ul>\n')
    size = []
    if sc.get('visitors'):
        size.append(f'Visitors in {sc["visitors_year"]}: {figure(sc["visitors"])}')
    if sc.get('staff'):
        size.append(f'Staff in {sc["staff_year"]}: {figure(sc["staff"])}' + (f' ({sc["staff_kind"]})' if sc.get('staff_kind') else ''))
    if size:
        o.append('    <h2>Visitors and staff</h2>\n    <ul class="plain">' + ''.join(f'<li>{escape(s)}</li>' for s in size))
        o.append(''.join(f'<li>{link(u, "Source")}</li>' for u in sc.get('sources') or [] if url_ok(u)) + '</ul>\n')

    if funders:
        o.append('    <h2>Funders with a page</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li><a href="../funders/{f["slug"]}.html">{escape(f["name"])}</a></li>' for f in funders) + '</ul>\n')

    if studies:
        o.append('    <h2>Studies that name it</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li><a href="../{u}">{escape(t)}</a></li>' for u, t in studies) + '</ul>\n')

    if rfs:
        o.append('    <h2>Concerns</h2>\n')
        for r in rfs:
            o.append(f'    <h3>{escape(r["heading"])}</h3>\n')
            pts = strings(r.get('points'))
            if pts:
                o.append('    <ul class="plain">' + ''.join(f'<li>{escape(s)}</li>' for s in pts) + '</ul>\n')

    elif why and not flags:
        o.append('    <h2>Concerns</h2>\n')
        o.append(f'    <p>{escape(why)}</p>\n')

    wc = strings(d.get('wider_context'))
    if wc:
        o.append('    <h2>Wider context</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li>{escape(s)}</li>' for s in wc) + '</ul>\n')

    press = d.get('press') if isinstance(d.get('press'), dict) else {}
    items = [i for i in press.get('items') or [] if isinstance(i, dict) and i.get('title')]
    if items or press.get('overall'):
        o.append('    <h2>Press</h2>\n')
        if press.get('overall'):
            o.append(f'    <p>{escape(press["overall"])}</p>\n')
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
                o.append(f'    <p>{escape(x[k])}</p>\n')

    visit = [(label, x[k]) for k, label in (('address', 'Address'), ('opening_hours', 'Opening hours'), ('admission_fee', 'Admission'))
             if isinstance(x.get(k), str) and x[k].strip()]
    if visit and not x.get('year_closed'):
        o.append('    <h2>Visit</h2>\n    <ul class="plain">')
        for label, v in visit:
            o.append(f'<li>{label}: {escape(v)}</li>')
        if url_ok(x.get('visit_url')):
            o.append(f'<li>{link(x["visit_url"], "Its own page for visitors")}</li>')
        o.append('</ul>\n')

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
    o.append(f'    <a class="open" href="../?space={quote(x["id"])}">Open on the globe</a>\n')
    if near:
        o.append(f'    <h2>More in {escape(x["city"] if near[0][0].get("city") == x.get("city") else x["country"])}</h2>\n')
        o.append('    <ul class="plain">' + ''.join(f'<li><a href="{s}.html">Who funds {escape(the(y["name"]))}?</a></li>' for y, s in near) + '</ul>\n')
    if country:
        o.append(f'    <p class="meta"><a href="../countries/{country}.html">Every space in {escape(THE.get(x["country"], x["country"]))}</a></p>\n')
    if city:
        o.append(f'    <p class="meta"><a href="../cities/{city}.html">Every space in {escape(x["city"])}</a></p>\n')
    o.append('  </main>\n' + FOOT + '</body>\n</html>\n')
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
    for s in sentences(x.get('funding')):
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
                                          'url': canon, 'about': org, 'isPartOf': WEBSITE,
                                          'breadcrumb': crumbs(('Funders', f'{SITE}/funders/'), (name, canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the funder</a>\n')
    o.append(bar(('Spaces', '../spaces/'), ('Funders', './')))
    o.append('  <main id="main">\n')
    o.append(f'    <h1>{escape(name)}: which museums does it fund?</h1>\n')
    if where:
        o.append(f'    <p class="meta">{escape(where)}</p>\n')
    o.append(f'    <p class="lead">{escape(pr["what"])}</p>\n')
    o.append(f'    <a class="open" href="../?funder={quote(f["key"], safe="")}">Open on the globe</a>\n')
    if pr.get('money'):
        o.append(f'    <h2>Where its money comes from</h2>\n    <p>{escape(pr["money"])}</p>\n')
    if pr.get('arts'):
        o.append(f'    <h2>In the arts</h2>\n    <p>{escape(pr["arts"])}</p>\n')
    o.append(f'    <h2>{n} museums and art spaces whose records name it as a funder</h2>\n    <ul class="plain">')
    for x, sl in sorted((recs[i] for i in f['spaces']), key=lambda r: r[0]['name'].lower()):
        g = gift(x, [name, f['spaces'][x['id']]])
        o.append(f'<li><a href="../spaces/{sl}.html">{escape(x["name"])}</a>, {escape(place(x))}{". " + escape(g) if g else ""}</li>')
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
    o.append('  </main>\n' + FOOT + '</body>\n</html>\n')
    return ''.join(o)


def funder_index(funders):
    title = titled('Who funds museums? Funders of the arts')
    desc = f'{len(funders):,} public bodies, foundations and companies that fund museums and art spaces, each with where its money comes from and the spaces whose records name it.'
    canon = f'{SITE}/funders/'
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc,
                                          'url': canon, 'breadcrumb': crumbs(('Funders', canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(*[(t, None if f == 'funders' else f'../{f}/') for t, f in SECTIONS]))
    o.append(f'  <main id="main">\n    <h1>Who funds museums and art spaces: the funders</h1>\n    <p>{escape(desc)}</p>\n')
    for k, label in KINDS:
        fs = [f for f in funders if f['kind'] == k]
        if fs:
            o.append(f'    <section class="country"><h2>{label}</h2><ul class="records">'
                     + ''.join(f'<li><a href="{f["slug"]}.html">{escape(f["name"])}</a> <span class="meta">{len(f["spaces"])}</span></li>' for f in fs)
                     + '</ul></section>\n')
    o.append('  </main>\n' + FOOT + '</body>\n</html>\n')
    return ''.join(o)


def shared_funders(rows, funders_of, up='../'):
    """The funders named by two or more of these spaces, most first."""
    n, by = defaultdict(int), {}
    for x, _ in rows:
        for f in funders_of.get(x['id'], ()):
            n[f['slug']] += 1
            by[f['slug']] = f
    top = sorted((k for k in n if n[k] > 1), key=lambda k: (-n[k], by[k]['name'].lower()))[:15]
    if not top:
        return ''
    return ('    <h2>Funders named by more than one of them</h2>\n    <ul class="plain">'
            + ''.join(f'<li><a href="{up}funders/{k}.html">{escape(by[k]["name"])}</a>, {n[k]} spaces</li>' for k in top) + '</ul>\n')


def place_line(x, s, town=False):
    city = f', {escape(x["city"])}' if town and x.get('city') else ''
    return f'<li><a href="../spaces/{s}.html">{escape(x["name"])}</a>{city}. {escape(x.get("funding") or "")}</li>\n'


def list_page(folder, label, title, h1, desc, rows):
    """An index: rows of (address, name, count), linking to the pages of one folder."""
    canon = f'{SITE}/{folder}/'
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc,
                                          'url': canon, 'breadcrumb': crumbs((label, canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(*[(t, None if f == folder else f'../{f}/') for t, f in SECTIONS]))
    o.append(f'  <main id="main">\n    <h1>{escape(h1)}</h1>\n    <p>{escape(desc)}</p>\n    <ul class="records country">')
    o.append(''.join(f'<li><a href="{sl}.html">{escape(n)}</a> <span class="meta">{k}</span></li>' for sl, n, k in rows))
    o.append('</ul>\n  </main>\n' + FOOT + '</body>\n</html>\n')
    return ''.join(o)


def city_page(c, country, sl, rows, funders_of, csl=None):
    canon = f'{SITE}/cities/{sl}.html'
    title = titled(f'Who funds museums in {c}, {country}?')
    desc = f'{len(rows)} museums, galleries and art spaces in {c}, {country}, each with who funds it and the sources.'
    up = [(country, f'countries/{csl}.html')] if csl else []
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc,
                                          'url': canon, 'about': {'@type': 'City', 'name': c, 'containedInPlace': {'@type': 'Country', 'name': country}},
                                          'breadcrumb': crumbs(('Cities', f'{SITE}/cities/'), *[(n, f'{SITE}/{u}') for n, u in up], (c, canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(('Spaces', '../spaces/'), ('Funders', '../funders/'), ('Cities', './'), *[(n, f'../{u}') for n, u in up], (c, None)))
    o.append(f'  <main id="main">\n    <h1>Who funds museums in {escape(c)}?</h1>\n    <p>{escape(desc)}</p>\n')
    o.append(shared_funders(rows, funders_of))
    o.append('    <h2>Every space</h2>\n    <ul class="plain">'
             + ''.join(place_line(x, s) for x, s in sorted(rows, key=lambda r: r[0]['name'].lower())))
    o.append('</ul>\n  </main>\n' + FOOT + '</body>\n</html>\n')
    return ''.join(o)


def flags_of(x):
    return {FLAG_SAME.get(f, f) for f in x.get('flags') or []}


def on_topic(x, flag):
    """The first sentence of the record that names the subject, with the one before it (or the heading it stands under), so
    "He is on the UK sanctions list" is never left without its "he". The words are the record's own."""
    words, d = topic_words(flag), x.get('details') or {}
    texts = [('', x.get(k)) for k in ('why_flagged', 'watch', 'funding')]
    for r in d.get('red_flags') or []:
        if isinstance(r, dict):
            texts += [((r.get('heading') or '').strip(), t) for t in strings(r.get('points'))]
    for heading, t in texts:
        ss = sentences(t)
        for i, one in enumerate(ss):
            if words.search(one):
                before = ss[i - 1] if i else f'{heading.rstrip(".:")}:' if heading else ''
                return f'{before} {one}'.strip()
    return ''


@lru_cache(None)
def topic_words(flag):
    # Names are matched as written (the company Shell, not a shell), other words in either case.
    return re.compile(r'\b(?:' + '|'.join(w if w[:1].isupper() else f'(?i:{w})' for w in split_words(TOPICS[flag][3])) + r')(?!\w)')


def topic_page(flag, rows):
    sl, h1, says, _ = TOPICS[flag]
    canon = f'{SITE}/topics/{sl}.html'
    title = titled(h1, f': {len(rows)} on record')
    desc = f'{len(rows)} museums and art spaces whose records show {says}, now or in the past, with the sources.'
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc,
                                          'url': canon, 'breadcrumb': crumbs(('Topics', f'{SITE}/topics/'), (h1, canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(('Spaces', '../spaces/'), ('Funders', '../funders/'), ('Topics', './'), (flag, None)))
    o.append(f'  <main id="main">\n    <h1>{escape(h1)}</h1>\n    <p>{escape(desc)}</p>\n')
    o.append('    <h2>What the records say</h2>\n    <ul class="plain">')
    for x, s in sorted(rows, key=lambda r: r[0]['name'].lower()):
        o.append(f'<li><a href="../spaces/{s}.html">{escape(x["name"])}</a>, {escape(place(x))}. {escape(on_topic(x, flag))}</li>\n')
    o.append('</ul>\n')
    o.append('  </main>\n' + FOOT + '</body>\n</html>\n')
    return ''.join(o)


def split_words(pattern):
    """The alternatives of a pattern, split at the bars outside brackets."""
    out, depth = [''], 0
    for ch in pattern:
        depth += (ch in '([') - (ch in ')]')
        if ch == '|' and not depth:
            out.append('')
        else:
            out[-1] += ch
    return out


def study_head(s):
    return STUDIES[s['key']][1] if s['key'] in STUDIES else s['title']


def study_file(s):
    return STUDY_PAGE.get(s['key']) or f'studies/{STUDIES[s["key"]][0] if s["key"] in STUDIES else slug_of(s["key"])}.html'


URL = re.compile(r'https?://[^\s\'"\]<>]+')


def cell(text, to, by_name):
    """A table cell of a study: a record, a list of records, or text whose addresses are links (as studies.html draws it)."""
    def record(name, label):
        return f'<a href="../spaces/{by_name[name]}.html">{escape(label)}</a>' if name in by_name else escape(label)
    if isinstance(to, str):
        return record(to, text)
    if isinstance(to, list):
        return ', '.join(record(name, label) for label, name in to)
    out, last, text = [], 0, str(text or '')
    found = [u.rstrip('.,;') for u in URL.findall(text)]
    if found and not re.search(r'\w', URL.sub('', text)):       # nothing but addresses: each is named by its site
        return ', '.join(link(u, re.sub(r'^https?://(?:www\.)?([^/?#]+).*', r'\1', u)) for u in dict.fromkeys(found))
    for m in URL.finditer(text):
        u = m.group(0).rstrip('.,;')
        out += [escape(text[last:m.start()]), link(u)]
        last = m.start() + len(u)
    return ''.join(out) + escape(text[last:])


def study_page(s, by_name, others):
    h1, canon = study_head(s), f'{SITE}/{study_file(s)}'
    title, desc = titled(h1), clip(s['summary'][0])
    o = [head(title, desc, canon, 1, STUDY_STYLE + ld({
        '@context': 'https://schema.org', '@type': 'Article', 'headline': h1, 'name': title, 'description': desc, 'url': canon,
        'mainEntityOfPage': canon, 'inLanguage': 'en', 'isAccessibleForFree': True, 'image': f'{SITE}/assets/icons/share-card.png',
        'author': PUBLISHER,
        'publisher': PUBLISHER,
        'isPartOf': WEBSITE,
        'breadcrumb': crumbs(('Studies', f'{SITE}/studies.html'), (h1, canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the study</a>\n')
    o.append(bar(('Studies', '../studies.html'), ('Spaces', '../spaces/'), ('Funders', '../funders/')))
    o.append(f'  <main id="main">\n    <h1>{escape(h1)}</h1>\n')
    if s.get('kick'):
        o.append(f'    <p class="meta">{escape(s["kick"])}</p>\n')
    o += [f'    <p>{escape(p)}</p>\n' for p in s['summary']]
    if s.get('stats'):
        o.append('    <h2>In numbers</h2>\n    <ul class="plain">' + ''.join(f'<li>{escape(n)} {escape(t)}</li>' for n, t in s['stats']) + '</ul>\n')
    if s.get('bullets'):
        o.append('    <h2>Findings</h2>\n    <ul class="plain">' + ''.join(f'<li>{escape(b)}</li>' for b in s['bullets']) + '</ul>\n')
    if s.get('timeline'):
        o.append('    <h2>Timeline</h2>\n    <ol class="plain">'
                 + ''.join(f'<li>{escape(t["date"])}: {escape(t["event"])}</li>' for t in s['timeline']) + '</ol>\n')
    for t in s.get('tables') or []:
        o.append(f'    <h2>{escape(t["title"])}</h2>\n    <div class="scroll" tabindex="0" role="region" aria-label="{escape(t["title"])}"><table><thead><tr>'
                 + ''.join(f'<th scope="col">{escape(h)}</th>' for h in t['head']) + '</tr></thead><tbody>\n')
        o += ['<tr>' + ''.join(
            f'<td data-h="{escape(h)}">{cell(c, to, by_name)}</td>' for h, c, to in zip(t['head'], r['cells'], r['links'])) + '</tr>\n' for r in t['rows']]
        o.append('</tbody></table></div>\n')
    named = [n for n in s.get('records') or [] if n in by_name]
    if named:
        o.append(f'    <h2>Museums and art spaces it names</h2>\n    <ul class="records">'
                 + ''.join(f'<li><a href="../spaces/{by_name[n]}.html">{escape(n)}</a></li>' for n in named) + '</ul>\n')
    if s.get('sources'):
        o.append(f'    <h2>Sources</h2>\n    <p class="src">{escape(s["sources"])}</p>\n')
    o.append(f'    <a class="open" href="../studies.html#{escape(s["key"])}">Open it among all the studies</a>\n')
    o.append('    <h2>Other studies</h2>\n    <ul class="plain">'
             + ''.join(f'<li><a href="../{study_file(p)}">{escape(study_head(p))}</a></li>' for p in others) + '</ul>\n')
    o.append('  </main>\n' + FOOT + '</body>\n</html>\n')
    return ''.join(o)


def moved(name, to, canon):
    """A page that sends the visitor on to the one that stays."""
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n<title>{escape(name)}</title>\n'
            f'<meta http-equiv="refresh" content="0; url={to}">\n<link rel="canonical" href="{canon}">\n'
            f'</head>\n<body><p><a href="{to}">{escape(name)}</a></p></body>\n</html>\n')


def llms(n, counts, studies):
    lines = [f'# {NAME}', '', f'> Who funds {n:,} museums, galleries and art spaces, the concerns raised about those funders, and the sources.', '',
             'Every page is plain HTML and gives its sources. When you use a record, link to its page.', '', '## Lists', '']
    for label, folder in SECTIONS:
        lines.append(f'- [{label}]({SITE}/{folder}/): {counts[folder]:,} pages')
    lines += ['', '## Topics', ''] + [f'- [{h1}]({SITE}/topics/{sl}.html)' for sl, h1, *_ in TOPICS.values()]
    lines += ['', '## Studies', '', f'- [Studies across the atlas]({SITE}/studies.html)', f'- [Who funds MoMA?]({SITE}/moma-money-map.html)',
              *(f'- [{study_head(s)}]({SITE}/{study_file(s)})' for s in studies if s['key'] not in STUDY_PAGE), '', '## About', '',
              f'- [Legal, corrections and removals]({SITE}/legal.html)', '', f'Full list of pages: {SITE}/sitemap.xml', '']
    return '\n'.join(lines)


def country_page(c, sl, rows, funders_of, cities=()):
    of = THE.get(c, c)
    canon = f'{SITE}/countries/{sl}.html'
    title = titled(f'Who funds museums in {of}?')
    desc = f'{len(rows)} museums, galleries and art spaces in {of}, each with who funds it and the sources.'
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc,
                                          'url': canon, 'about': {'@type': 'Country', 'name': c},
                                          'breadcrumb': crumbs(('Countries', f'{SITE}/countries/'), (c, canon))}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(('Spaces', '../spaces/'), ('Funders', '../funders/'), ('Countries', './'), (c, None)))
    o.append(f'  <main id="main">\n    <h1>Who funds museums in {escape(of)}?</h1>\n    <p>{escape(desc)}</p>\n')
    if cities:
        o.append('    <h2>By city</h2>\n    <ul class="records">' + ''.join(
            f'<li><a href="../cities/{s}.html">{escape(n)}</a> <span class="meta">{k}</span></li>' for s, n, k in cities) + '</ul>\n')
    o.append(shared_funders(rows, funders_of))
    o.append('    <h2>Every space</h2>\n    <ul class="plain">'
             + ''.join(place_line(x, s, True) for x, s in sorted(rows, key=lambda r: r[0]['name'].lower())))
    o.append('</ul>\n  </main>\n' + FOOT + '</body>\n</html>\n')
    return ''.join(o)


def missing_page():
    page = head(f'Page not found – {NAME}', 'This address does not exist.', f'{SITE}/404.html', 0, '  <meta name="robots" content="noindex">\n')
    # Served at any depth, so its own addresses start at the root.
    page = page.replace('="assets/', '="/assets/').replace(f'  <link rel="canonical" href="{SITE}/404.html">\n', '')
    return (page + f'<body>\n  <nav class="bar" aria-label="Atlas"><a href="/">{NAME}</a><a href="/spaces/">Spaces</a><a href="/funders/">Funders</a></nav>\n'
            '  <main id="main">\n    <h1>Page not found</h1>\n    <p>The list of <a href="/spaces/">spaces</a> has every record, and there are lists by <a href="/countries/">country</a>, <a href="/cities/">city</a>, <a href="/funders/">funder</a> and <a href="/topics/">topic</a>.</p>\n  </main>\n' + FOOT + '</body>\n</html>\n')


def index_page(rows, countries=()):
    by = defaultdict(list)
    for x, sl in rows:
        by[x.get('country') or 'Elsewhere'].append((x, sl))
    title = f'Who funds {len(rows):,} museums and art spaces – {NAME}'
    desc = (f'Space by space: {len(rows):,} museums, galleries and art spaces in '
            f'{len(by)} countries and territories, each with who funds it and the sources.')
    canon = f'{SITE}/spaces/'
    o = [head(title, desc, canon, 1, ld({'@context': 'https://schema.org', '@type': 'CollectionPage',
                                          'name': title, 'description': desc, 'url': canon}))]
    o.append('<body>\n  <a class="skip" href="#main">Skip to the list</a>\n')
    o.append(bar(*[(t, None if f == 'spaces' else f'../{f}/') for t, f in SECTIONS]))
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
    o.append('  </main>\n' + FOOT + '</body>\n</html>\n')
    return ''.join(o)


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / '_site')
    data = unlabel(json.loads(SRC.read_text()))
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
    recs_by_slug = {sl: x for x, sl in rows}
    by_country, by_city = defaultdict(list), defaultdict(list)
    for r in rows:
        by_country[r[0].get('country')].append(r)
        by_city[(r[0].get('city'), r[0].get('country'))].append(r)
    countries = {c: slug_of(c) for c, rs in by_country.items() if c and len(rs) >= MIN_COUNTRY}
    if len(set(countries.values())) != len(countries):
        sys.exit('two countries share an address in countries/')
    # A city that is its own country (Singapore, Monaco) has the country page already.
    cities = {k: slug_of(' '.join(k)) for k, rs in by_city.items() if all(k) and len(rs) >= MIN_CITY and k[0] != k[1]}
    if len(set(cities.values())) != len(cities):
        sys.exit('two cities share an address in cities/')
    by_topic = {f: [r for r in rows if f in flags_of(r[0]) and on_topic(r[0], f)] for f in TOPICS}
    by_topic = {f: rs for f, rs in by_topic.items() if rs}
    dates = {x['id']: max(filter(None, (day((x.get('details') or {}).get('retrieved')), day(x.get('research_retrieved')))), default=None) for x in data}
    newest = lambda ids: max(filter(None, (dates[i] for i in ids)), default=None)
    funders = read_funders(data)
    funders_of = defaultdict(list)
    for f in sorted(funders, key=lambda f: -len(f['spaces'])):
        for i in f['spaces']:
            funders_of[i].append(f)

    studies = json.loads((ROOT / 'assets/studies.json').read_text())
    by_name = {}
    for x, sl in rows:
        by_name.setdefault(x['name'], sl)
    studies_of = defaultdict(list)
    for s in studies:
        for n in s.get('records') or []:
            # The Epstein study also lists links that did not hold up as a flag; those records' pages do not point to it.
            if n in by_name and (s['key'] != 'epstein' or 'Epstein-linked' in flags_of(recs_by_slug[by_name[n]])):
                studies_of[by_name[n]].append((study_file(s), 'Who funds MoMA? The map' if s['key'] == 'moma' else study_head(s)))

    def neighbours(r, n=6):
        """The next spaces in the same city, else in the country, going round, so every page is linked from others."""
        for group in (by_city[(r[0].get('city'), r[0].get('country'))], by_country[r[0].get('country')]):
            if len(group) > 1:
                at = group.index(r)
                return [group[(at + k) % len(group)] for k in range(1, min(n, len(group) - 1) + 1)]
        return []

    for x, sl in rows:
        html, mod = space_page(x, sl, funders_of[x['id']], neighbours((x, sl)), countries.get(x.get('country')),
                               cities.get((x.get('city'), x.get('country'))), studies_of[sl])
        (sp / f'{sl}.html').write_text(html)
        urls.append((f'{SITE}/spaces/{sl}.html', mod))
    (sp / 'index.html').write_text(index_page(rows, countries))
    for name in ('funders', 'countries', 'cities', 'topics', 'studies'):
        (out / name).mkdir(exist_ok=True)
    for f in funders:
        (out / 'funders' / f'{f["slug"]}.html').write_text(funder_page(f, recs))
        pages.append((f'{SITE}/funders/{f["slug"]}.html', newest(f['spaces'])))
    (out / 'funders' / 'index.html').write_text(funder_index(funders))
    for c, csl in sorted(countries.items()):
        (out / 'countries' / f'{csl}.html').write_text(country_page(
            c, csl, by_country[c], funders_of,
            sorted(((s, k[0], len(by_city[k])) for k, s in cities.items() if k[1] == c), key=lambda r: (-r[2], r[1]))))
        pages.append((f'{SITE}/countries/{csl}.html', newest(x['id'] for x, _ in by_country[c])))
    for (c, land), sl in sorted(cities.items()):
        rs = by_city[(c, land)]
        (out / 'cities' / f'{sl}.html').write_text(city_page(c, land, sl, rs, funders_of, countries.get(land)))
        pages.append((f'{SITE}/cities/{sl}.html', newest(x['id'] for x, _ in rs)))
    for f, rs in by_topic.items():
        (out / 'topics' / f'{TOPICS[f][0]}.html').write_text(topic_page(f, rs))
        pages.append((f'{SITE}/topics/{TOPICS[f][0]}.html', newest(x['id'] for x, _ in rs)))
    for s in studies:
        if s['key'] not in STUDY_PAGE:
            (out / study_file(s)).write_text(study_page(s, by_name, [p for p in studies if p is not s]))
            pages.append((f'{SITE}/{study_file(s)}', None))
    (out / 'studies' / 'index.html').write_text(moved('Studies', '../studies.html', f'{SITE}/studies.html'))
    # studies.html draws the studies from JavaScript; its list of them is written here, so it can be read without. Its script
    # takes each study's own page from the list.
    page = out / 'studies.html'
    if page.is_file():
        t = page.read_text()
        if STUDY_LIST not in t:
            sys.exit('studies.html has no empty list to write the studies into')
        page.write_text(t.replace(STUDY_LIST, STUDY_LIST.replace('></ol>', '>') + ''.join(
            f'<li><a href="{study_file(s)}" data-study="{escape(s["key"])}">{escape(study_head(s))}</a>'
            f'<span class="meta">{escape(s["kick"])}</span></li>' for s in studies) + '</ol>'))
    (out / 'countries' / 'index.html').write_text(list_page(
        'countries', 'Countries', titled('Who funds museums, country by country'), 'Who funds museums, country by country',
        f'{len(countries)} countries with {MIN_COUNTRY} or more museums and art spaces on record, each space with who funds it.',
        sorted(((s, c, len(by_country[c])) for c, s in countries.items()), key=lambda r: r[1])))
    (out / 'cities' / 'index.html').write_text(list_page(
        'cities', 'Cities', titled('Who funds museums, city by city'), 'Who funds museums, city by city',
        f'{len(cities)} cities with {MIN_CITY} or more museums and art spaces on record, each space with who funds it.',
        sorted(((s, ', '.join(k), len(by_city[k])) for k, s in cities.items()), key=lambda r: r[1])))
    (out / 'topics' / 'index.html').write_text(list_page(
        'topics', 'Topics', titled('Museum funding controversies by topic'), 'Museum funding controversies by topic',
        'Museums and art spaces by the concern on record: fossil fuels, tobacco, arms, sanctions, protests, censorship and more, with the sources.',
        [(TOPICS[f][0], TOPICS[f][1], len(rs)) for f, rs in by_topic.items()]))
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
            (sp / f'{old}.html').write_text(moved(x['name'], f'{sl}.html', f'{SITE}/spaces/{sl}.html'))

    base = re.findall(r'<loc>([^<]+)</loc>', BASE_SITEMAP.read_text())
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    # A list page changed when the newest page under it did.
    hubs = []
    for _, f in SECTIONS:
        mods = [m for u, m in pages + urls if m and u.startswith(f'{SITE}/{f}/')]
        hubs.append((f'{SITE}/{f}/', max(mods) if mods else None))
    for u, mod in [(u, None) for u in base] + hubs + pages + urls:
        lm = f'<lastmod>{mod}</lastmod>' if mod else ''
        lines.append(f'  <url><loc>{escape(u)}</loc>{lm}</url>')
    lines.append('</urlset>')
    (out / 'sitemap.xml').write_text('\n'.join(lines) + '\n')
    (out / 'llms.txt').write_text(llms(len(rows), {'spaces': len(rows), 'funders': len(funders), 'countries': len(countries),
                                                   'cities': len(cities), 'topics': len(by_topic)}, studies))
    # The release number on the CSS links changes at every release; a page that differs only there has not changed.
    hashes = {}
    for u in base + [u for u, _ in hubs + pages + urls]:
        f = out / (u[len(SITE) + 1:] + ('index.html' if u.endswith('/') else ''))
        if f.is_file():
            hashes[u] = hashlib.sha256(re.sub(r'\?v=\d+', '', f.read_text()).encode()).hexdigest()[:12]
    (out / 'page-hashes.json').write_text(json.dumps(hashes, indent=0))
    print(f'{len(rows)} space, {len(funders)} funder, {len(countries)} country, {len(cities)} city, {len(by_topic)} topic and {len(studies) - len(STUDY_PAGE)} study pages, and sitemap.xml '
          f'({len(base) + len(hubs) + len(pages) + len(urls)} URLs) in {out}')


if __name__ == '__main__':
    main()
