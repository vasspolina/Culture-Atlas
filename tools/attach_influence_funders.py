#!/usr/bin/env python3
"""Add the checked findings on who bought influence in a space, and what kind, to the records' funding text.

A deep-research run of 29 Nov 2026 with three-vote adversarial checking kept eleven findings: BP at six UK institutions,
Equinor and Adani Green Energy at the Science Museum, the Sackler name taken off seven museums, and the Royal Commission
for AlUla with the Centre Pompidou. A second run the same day (file suffix b) kept twelve on arms, finance, states and
gambling: Kanders at the Whitney, Raytheon and the Adani-Elbit link at the Science Museum, Leonardo at MAXXI, Koch at the
Met and Lincoln Center, Leon Black at MoMA, the UAE at the Louvre Abu Dhabi and the Louvre, Qatar Museums at the Met and
Denise Coates at the Courtauld. Names with no claim that survived either run are not entered. The rows are in data/research_attach/influence_funders_<date>.json: the record
id, the funder, its type, the kind of influence, the years, current or ended, a short clause for the funding line, the
full point for the Details card, and its sources. Where the stated reason and the campaigners' account differ, the point
gives both; where an announcement and an end date differ, it gives both.

For each row this appends the short clause to `funding` and the point, with the sources' outlets in brackets as the
card's other points have them, to details.funding (each once; the funding line stays short, since the chat sends it
uncut), adds the sources to `sources` and field_sources.funding, adds
any `add_flags`, and adds `add_link` to funder_links in the form the records use ({funder, institutions}, the count the
other records already show for that funder). A funder named at fewer than three records gets no link, as in
tools/attach_research.py. Re-running changes nothing. Then tools/clean_data.py (which grades) and tools/embed_data.py run.
Usage: python3 tools/attach_influence_funders.py [data/research_attach/influence_funders_2026-11-29b.json] [--dry]
(with no file it applies the first run's rows)
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
args = [a for a in sys.argv[1:] if a != '--dry']
dry = '--dry' in sys.argv
src = Path(args[0]) if args else ROOT / 'data' / 'research_attach' / 'influence_funders_2026-11-29.json'
date = src.stem.rsplit('_', 1)[-1][:10]
rows = json.load(open(src, encoding='utf-8'))
path = ROOT / 'institutions.json'
records = json.load(open(path, encoding='utf-8'))
by_id = {r['id']: r for r in records}

OUTLETS = {'theartnewspaper.com': 'The Art Newspaper', 'bp.com': 'BP', 'hyperallergic.com': 'Hyperallergic',
           'artnotoil.org.uk': 'Art Not Oil', 'en.wikipedia.org': 'Wikipedia', 'metmuseum.org': 'The Met',
           'centrepompidou.fr': 'Centre Pompidou', 'raytheon.co.uk': 'Raytheon UK', 'bylinetimes.com': 'Byline Times',
           'adani.com': 'Adani', 'leonardo.com': 'Leonardo', 'qna.org.qa': 'Qatar News Agency',
           'lincolncenter.org': 'Lincoln Center', 'nycballet.com': 'New York City Ballet',
           'culture.gouv.fr': 'French Ministry of Culture', 'senat.fr': 'French Senate', 'courtauld.ac.uk': 'The Courtauld'}


def outlets(urls):
    names = []
    for u in urls:
        host = u.split('/')[2].removeprefix('www.')
        n = OUTLETS.get(host, host)
        if n not in names:
            names.append(n)
    return '; '.join(names)


changed = set()
for row in rows:
    r = by_id.get(row['id'])
    if not r:
        raise SystemExit(f"{row['id']}: no such record")
    funding = (r.get('funding') or '').strip()
    if row['short'] and row['short'] not in funding:
        r['funding'] = f"{funding} {row['short']}".strip()
        changed.add(r['id'])
    point = f"{row['point'].rstrip('.')} ({outlets(row['sources'])})."
    pts = r.setdefault('details', {}).setdefault('funding', [])
    if point not in pts:
        pts.append(point)
        changed.add(r['id'])
    for u in row['sources']:
        if u not in r.setdefault('sources', []):
            r['sources'].append(u)
            changed.add(r['id'])
    fs = r.setdefault('field_sources', {}).setdefault('funding', {
        'urls': [], 'basis': 'the funding line', 'retrieved': date})
    for u in row['sources']:
        if u not in fs['urls']:
            fs['urls'].append(u)
            changed.add(r['id'])
    for f in row.get('add_flags', []):
        if f not in (r.get('flags') or []):
            r['flags'] = (r.get('flags') or []) + [f]
            changed.add(r['id'])
    link = row.get('add_link')
    if link and not any(l.get('funder') == link['funder'] for l in r.get('funder_links') or []):
        r['funder_links'] = sorted((r.get('funder_links') or []) + [link], key=lambda l: -l['institutions'])
        changed.add(r['id'])

print(f'{len(rows)} findings, {len(changed)} records changed:', ', '.join(sorted(changed)) or 'none')
if dry:
    sys.exit()
json.dump(records, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=True)
subprocess.run([sys.executable, str(ROOT / 'tools' / 'clean_data.py')], check=True)
subprocess.run([sys.executable, str(ROOT / 'tools' / 'embed_data.py')], check=True)
