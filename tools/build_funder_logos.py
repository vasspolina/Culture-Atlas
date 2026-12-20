"""Builds the logos the money map sets beside a company's name (assets/funder-logos.png and assets/funder-logos.json).

For each company with a head office on record (kind 'corp' in assets/hq.json) this looks the name up on Wikidata (one batch of queries to its query service), takes
its "small logo or icon" (P8972) or else its "logo image" (P154), and saves the file from Wikimedia Commons into a cache
folder. tools/pack_funder_logos.mjs then draws every file as a one-colour mask and packs them into one sheet; the page
tints the mask in the company colour, so no logo brings its own colours onto the map.

    python3 tools/build_funder_logos.py            # look up, download, pack
    python3 tools/build_funder_logos.py --pack     # pack again from the cache, no network
    python3 tools/build_funder_logos.py --add      # only the names with no logo in the sheet yet: look up, download, and
                                                   # set them under the logos the sheet has (tools/append_funder_logos.py)

A name can match the wrong Wikidata item, so every match is written to data/funder_logos_sources.json with the item's
label and description: read it after a run. WRONG lists the names that must not take a logo (a wrong match, or a body
whose logo on Commons is not its own); PICK names the item for a name the search gets wrong.
The logos are trade marks of their owners, shown to identify the funder; the source file of each is in the sources file.

On 17 Dec 2026 (user: "look for more logos for the other companies") the 489 companies still without a logo were looked
up again with more spellings (more legal forms cut off, "The" and "PJSC" dropped from the front, "&" for "and") in twenty
languages. Every match was read by hand; the ones that are the right company are in data/funder_logos_picks.json (name ->
Wikidata item), which PICK takes in, so a run finds them again by their item and not by their name. The rest have no
logo on Wikidata: Danone, ING, DBS, Wesfarmers and Gagosian among them.

On 20 Dec 2026 (user: "find logos for the remaining companies on Commons") those were looked for on Commons itself.
Its full-text search refused the requests as too busy, so the files came from two lookups that do not use it: the files
on each company's Wikipedia article (English, German, French and the language of its country) whose name says "logo",
and Commons file names that begin with the company's name. Every candidate was read by hand; 35 are the company's own
mark and draw cleanly as one colour. They are in data/funder_logos_commons.json (name -> Commons file), which a run
takes when Wikidata has no logo for the name. Left out: marks that are white letters on a block of colour (Mastercard,
American Express, Dulux, Stadtwerke Düsseldorf), a parent's or a sister company's mark (LVMH for Moët Hennessy, Be Charge
for Eni Plenitude, AXA Equitable for AXA), and files of another body with the same name.
"""
import json, os, re, subprocess, sys, time, unicodedata, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.environ.get('LOGO_CACHE') or os.path.join(ROOT, 'build', 'funder-logos')
SOURCES = os.path.join(ROOT, 'data', 'funder_logos_sources.json')
UA = 'funder-logo-lookup/1.0 (static site build script)'

# Names that take no logo, and names whose Wikidata item is given by hand. Filled in after reading the sources file.
# Checked by hand on 16 Nov 2026 against data/funder_logos_sources.json.
WRONG = {
    'KPBS Public Media (San Diego State University)',  # matched San Diego State University; the station has no logo on Wikidata
    'Vlaamse Gemeenschapscommissie (VGC)',  # matched Video Games Chronicle; the commission has no logo on Wikidata
    # Read by hand on 17 Dec 2026, from the wider search.
    'Aqualand',  # the Australian developer; matched a chain of water parks
    'Banco de la Producción S.A.',  # Banpro of Nicaragua; matched Produbanco of Ecuador
    'Century Bank',  # the bank in Santa Fe; matched the Century Bank of New England
    'Dulux (AkzoNobel)',  # matched AkzoNobel, whose mark is not Dulux's
    'Golden Harvest Group',  # the Bangladeshi group; matched the Hong Kong film company
    'Heaven Hill Distilleries, Inc.',  # its "logo" on Wikidata is a photograph of the distillery
    'MPB',  # the British camera reseller; matched Mississippi Public Broadcasting
    'MillerKnoll, Inc.',  # matched Herman Miller, one of its two brands
    'Phillips',  # the auction house; matched Philips
    'Scotiabank',  # its logo on Wikidata is the French one, "Banque Scotia"
    'Viking Holdings Ltd',  # the cruise line; matched a football club, a car and a tyre
    'Wiener Städtische Versicherung AG',  # matched Vienna Insurance Group, its parent, whose mark is another
}
PICK = {
    'Citadel (Ken Griffin)': 'Q2974366',  # Citadel LLC, not the television series
    'Global Media & Entertainment Limited (Global)': 'Q5570585',  # the British media company, not Canada's Global TV
    'UniCredit Bank S.A. (Romania)': 'Q4682050',  # UniCredit Bank Romania, not the Hungarian bank
}
# The matches of 17 Dec 2026, each read by hand (see the note above).
PICKS_FILE = os.path.join(ROOT, 'data', 'funder_logos_picks.json')
if os.path.exists(PICKS_FILE):
    PICK.update({n: q for n, q in json.load(open(PICKS_FILE, encoding='utf-8')).items() if n not in PICK})
# Name -> Commons file, for names with no logo on Wikidata whose file was found on Commons and read by hand.
COMMONS_FILE = os.path.join(ROOT, 'data', 'funder_logos_commons.json')
COMMONS = json.load(open(COMMONS_FILE, encoding='utf-8')) if os.path.exists(COMMONS_FILE) else {}

SUFFIX = re.compile(r'(,?\s+(AG|SA|S\.A\.|S\.A\.B\. de C\.V\.|Inc\.?|LLC|Ltd\.?|Limited|Corporation|Company|Co\.|plc|S\.p\.A\.|SE|'
                    r'AG & Co\. KGaA|AKTIENGESELLSCHAFT|Aktiengesellschaft|N\.V\.|Nyrt\.|a\.s\.|A/S|AD|K\.S\.C\.P\.|U\.A\.|eG|Zrt\.|Kft\.))+$')


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', s)


def variants(name):
    """The spellings to search: the name, the name without its brackets, what the brackets hold, each without a legal form."""
    out = [name, re.sub(r'\s*\(.*?\)', '', name).strip()]
    for inner in re.findall(r'\((.*?)\)', name):
        inner = re.sub(r'^(now|formerly)\s+', '', inner.split(',')[0]).strip()
        if len(inner) > 2: out.append(inner)
    out += [SUFFIX.sub('', v).strip(' ,') for v in list(out)]
    seen, res = set(), []
    for v in out:
        if v and v.lower() not in seen: seen.add(v.lower()); res.append(v)
    return res


SPARQL = 'https://query.wikidata.org/sparql'
LANGS = ('en', 'mul', 'de', 'fr', 'es', 'it', 'nl', 'pt')


def sparql(q):
    data = urllib.parse.urlencode({'query': q}).encode()
    for attempt in range(6):
        try:
            req = urllib.request.Request(SPARQL, data=data, headers={'User-Agent': UA, 'Accept': 'application/sparql-results+json'})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)['results']['bindings']
        except Exception as e:
            if attempt == 5: raise
            print('  query retry', e); time.sleep(15 * (attempt + 1))


def alt_of(r, first):
    """The item's full logo, where it has a small one too and they are two files."""
    if not (r.get('small') and r.get('logo')): return None
    f = urllib.parse.unquote(r['logo']['value'].rsplit('/', 1)[1]).replace('_', ' ')
    return f if f != first else None


def lookup_all(names):
    """Every name's Wikidata item in one batch of queries: an item whose label or alias is one of the name's spellings
    and that has a logo. Where several match, the one with the most Wikipedia articles, a small logo before a big one."""
    spell = {}
    for n in names:
        for v in ([PICK[n]] if n in PICK else variants(n)):
            spell.setdefault(v, set()).add(n)
    best, strings = {}, sorted(s for s in spell if not re.fullmatch(r'Q\d+', s))
    for i in range(0, len(strings), 60):
        vals = ' '.join(json.dumps(v, ensure_ascii=False) + '@' + l for v in strings[i:i + 60] for l in LANGS)
        rows = sparql(f"""SELECT ?s ?i ?small ?logo ?links ?label ?desc WHERE {{
          VALUES ?s {{ {vals} }}
          {{ ?i rdfs:label ?s }} UNION {{ ?i skos:altLabel ?s }}
          OPTIONAL {{ ?i wdt:P8972 ?small }} OPTIONAL {{ ?i wdt:P154 ?logo }}
          FILTER(BOUND(?small) || BOUND(?logo))
          ?i wikibase:sitelinks ?links.
          OPTIONAL {{ ?i rdfs:label ?label FILTER(LANG(?label) = "en") }}
          OPTIONAL {{ ?i schema:description ?desc FILTER(LANG(?desc) = "en") }} }}""")
        for r in rows:
            f = urllib.parse.unquote((r.get('small') or r['logo'])['value'].rsplit('/', 1)[1]).replace('_', ' ')
            m = {'item': r['i']['value'].rsplit('/', 1)[1], 'label': r.get('label', {}).get('value', ''),
                 'description': r.get('desc', {}).get('value', ''), 'file': f, 'links': int(r['links']['value'])}
            if alt_of(r, f): m['alt'] = alt_of(r, f)
            for n in spell.get(r['s']['value'], ()):
                if n not in best or m['links'] > best[n]['links']: best[n] = m
        time.sleep(2)
    picked = [n for n in names if n in PICK]
    if picked:
        ids = ' '.join('wd:' + PICK[n] for n in picked)
        for r in sparql(f"""SELECT ?i ?small ?logo ?label ?desc WHERE {{ VALUES ?i {{ {ids} }}
          OPTIONAL {{ ?i wdt:P8972 ?small }} OPTIONAL {{ ?i wdt:P154 ?logo }}
          OPTIONAL {{ ?i rdfs:label ?label FILTER(LANG(?label) = "en") }}
          OPTIONAL {{ ?i schema:description ?desc FILTER(LANG(?desc) = "en") }} }}"""):
            if not (r.get('small') or r.get('logo')): continue
            q = r['i']['value'].rsplit('/', 1)[1]
            f = urllib.parse.unquote((r.get('small') or r['logo'])['value'].rsplit('/', 1)[1]).replace('_', ' ')
            for n in picked:
                if PICK[n] == q:
                    best[n] = {'item': q, 'label': r.get('label', {}).get('value', ''), 'description': r.get('desc', {}).get('value', ''), 'file': f, 'links': 0}
                    if alt_of(r, f): best[n]['alt'] = alt_of(r, f)
    return best


def download(fname, dest):
    # A thumbnail in one of the sizes Wikimedia keeps ready (500 px), never the original: the original of an SVG is
    # rendered on request and the servers turn away clients that ask for many of those.
    url = 'https://commons.wikimedia.org/wiki/Special:FilePath/' + urllib.parse.quote(fname.replace(' ', '_')) + '?width=500'
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60) as r:
                data = r.read()
            with open(dest, 'wb') as f: f.write(data)
            return True
        except Exception as e:
            if attempt == 5: print('  could not download', fname, e); return False
            time.sleep(20 * (attempt + 1))


def wanted(o):
    """A company, or a person or family whose company was picked by hand (the map draws a logo for both kinds)."""
    return o['k'] == 'corp' or (o['k'] == 'priv' and o['n'] in PICK)


def main():
    os.makedirs(CACHE, exist_ok=True)
    add = '--add' in sys.argv
    assets = os.path.join(ROOT, 'assets')
    orgs = json.load(open(os.path.join(assets, 'hq.json'), encoding='utf-8'))['org']
    # With --add the sheet stays as it is and only the names with an office that has no logo in it are looked up.
    have = set(json.load(open(os.path.join(assets, 'funder-logos.json'), encoding='utf-8'))) if add else set()
    if '--pack' not in sys.argv:
        names = sorted({o['n'] for k, o in orgs.items() if wanted(o) and k not in have} - WRONG)
        matches = lookup_all(names)
        for n in names:
            if n in COMMONS and n not in matches:
                matches[n] = {'description': 'Commons file found by name and read by hand, 20 Dec 2026', 'file': COMMONS[n],
                              'item': None, 'label': n, 'links': 0}
        found = json.load(open(SOURCES, encoding='utf-8')) if add else {}
        for n in names:
            m = matches.get(n)
            if not m: print('no logo:', n); continue
            # The small logo, and the full one beside it where the item has both: the packer that adds to the sheet
            # takes the second when the first leaves no mark (Netflix's icon is a solid block, its word is not).
            for f, ext in ((m['file'], '.img'), (m.get('alt'), '.alt.img')):
                dest = os.path.join(CACHE, norm(n) + ext)
                if f and not os.path.exists(dest):
                    if download(f, dest): time.sleep(1.5)
            if not os.path.exists(os.path.join(CACHE, norm(n) + '.img')): continue
            found[n] = m
            print('ok:', n, '=', m['label'], '|', m['description'], '|', m['file'])
            with open(SOURCES, 'w', encoding='utf-8') as f:
                json.dump(found, f, ensure_ascii=False, indent=1, sort_keys=True); f.write('\n')
    src = json.load(open(SOURCES, encoding='utf-8'))
    # One line per office key for the packer: the key the map knows the funder by, and the cached file of its logo.
    jobs = []
    for key, o in orgs.items():
        m = src.get(o['n'])
        if not wanted(o) or not m or o['n'] in WRONG or key in have: continue
        path = os.path.join(CACHE, norm(o['n']) + '.img')
        alt = os.path.join(CACHE, norm(o['n']) + '.alt.img')
        if os.path.exists(path): jobs.append({'key': key, 'name': o['n'], 'path': path, 'paths': [path] + ([alt] if os.path.exists(alt) else [])})
    jobs_path = os.path.join(CACHE, 'jobs.json')
    json.dump(jobs, open(jobs_path, 'w', encoding='utf-8'))
    if add: subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'append_funder_logos.py'), jobs_path, assets], check=True)
    else: subprocess.run(['node', os.path.join(ROOT, 'tools', 'pack_funder_logos.mjs'), jobs_path, assets], check=True)


if __name__ == '__main__':
    main()
