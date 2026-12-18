#!/usr/bin/env python3
"""Attach the cases of works that were altered, removed or cancelled to the records of the spaces where it happened.

A case says that a work or an exhibition announced by the space was altered, taken off display after opening, or cancelled or postponed
before opening, at the request or under the pressure of someone other than the artist, or by the space against the artist's wishes. It is
told as the chronology of decisions: what was announced, who objected, what was decided and the reason given, what the public saw, what
the artist said, and what followed. The checked rows are kept in data/changed_works.json so the record can be rebuilt from this repo
alone. Each record gets a `changed_works` list:
  {work, artist, year, outcome: altered|removed|cancelled, by: [who pressed, by kind], by_name,
   steps: [{date, stage: announced|objection|decision|shown|response|after, text, url}],
   documents: {announcement, statement, response}, sources: [urls]}
Who pressed is only ever what a cited source says: every step carries the page it is taken from.
A row that fails a rule below is listed and skipped, never repaired. Re-running replaces the field on every record, so it is safe to repeat.
Usage: python3 tools/import_changed_works.py [out.json ...]   (with files: they are merged into data/changed_works.json first)
       then python3 tools/clean_data.py && python3 tools/embed_data.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / 'data/changed_works.json'
PINS = ROOT / 'data/changed_works_pins.json'
OUTCOMES = {'altered', 'removed', 'cancelled'}
BY = {'government', 'funder', 'leadership', 'community', 'staff', 'legal', 'security'}
STAGES = ['announced', 'objection', 'decision', 'shown', 'response', 'after']
DOCS = ['announcement', 'statement', 'response']
# The month of May is not a hedge: 'may' counts only in lower case.
HEDGES = re.compile(r'\b(may|(?i:might|reportedly|allegedly|arguably|likely|appears?|seems?|believed to|said to))\b')
DASHES = re.compile('[–—]')
URL = re.compile(r'https?://\S+$')
DATE = re.compile(r'\d{4}(-\d{2}(-\d{2})?)?$')


def problems(row, ids):
    out = []
    if row.get('id') not in ids:
        out.append('no record with that id')
    for k in ('work', 'artist', 'by_name'):
        if not (row.get(k) or '').strip():
            out.append(k)
    if not re.fullmatch(r'\d{4}', str(row.get('year') or '')):
        out.append('year')
    if row.get('outcome') not in OUTCOMES:
        out.append('outcome')
    by = row.get('by') or []
    if not by or any(b not in BY for b in by):
        out.append('by')
    steps = row.get('steps') or []
    stages = [s.get('stage') for s in steps]
    if any(s not in STAGES for s in stages):
        out.append('stage')
    if 'decision' not in stages or 'shown' not in stages:
        out.append('needs a decision step and a shown step')
    dates = [s.get('date') or '' for s in steps]
    if any(not DATE.match(d) for d in dates):
        out.append('step date')
    elif dates != sorted(dates, key=lambda d: (d + '-00-00')[:10]):
        out.append('steps out of order')
    for s in steps:
        text = s.get('text') or ''
        if not text or len(text.split()) > 35:
            out.append('step length: ' + str(s.get('stage')))
        if HEDGES.search(text):
            out.append('hedge: ' + HEDGES.search(text).group(0))
        if DASHES.search(text):
            out.append('dash')
        if not URL.match(s.get('url') or ''):
            out.append('step without a source: ' + str(s.get('stage')))
    docs = row.get('documents') or {}
    if any(k not in DOCS or not URL.match(v or '') for k, v in docs.items()):
        out.append('documents')
    if len({u for u in row.get('sources') or [] if URL.match(u or '')}) < 2:
        out.append('fewer than two sources')
    return out


def main():
    records = json.load(open(ROOT / 'institutions.json', encoding='utf-8'))
    # Spaces the cases needed and the atlas did not hold (data/changed_works_pins.json: n, c "City, Country", tier, s, lat, lng,
    # website, funding, note, sources). A record is added only if none with that id exists.
    pins = json.load(open(PINS, encoding='utf-8')) if PINS.exists() else []
    have = {r['id'] for r in records}
    for d in pins:
        rid = re.sub(r'[^a-z0-9]+', '-', d['n'].lower()).strip('-')
        if rid in have:
            continue
        city, _, country = d['c'].rpartition(', ')
        records.append({'name': d['n'], 'location': d['c'], 'city': city, 'country': country, 'tier': d['tier'], 'size': d['s'],
                        'sources': d['sources'], 'lat': d['lat'], 'lon': d['lng'], 'id': rid, 'website': d['website'],
                        'funding': d['funding'], 'watch': d['note']})
        print('added the space', rid)
    ids = {r['id'] for r in records}
    rows = json.load(open(STORE, encoding='utf-8')) if STORE.exists() else []
    key = lambda q: (q.get('id'), q.get('work'), str(q.get('year')))
    for path in sys.argv[1:]:
        for row in json.load(open(path, encoding='utf-8')):
            rows = [q for q in rows if key(q) != key(row)] + [row]

    kept, skipped = [], []
    for row in rows:
        p = problems(row, ids)
        (skipped if p else kept).append((row, p))
    STORE.write_text(json.dumps([r for r, _ in kept], ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    by = {r['id']: r for r in records}
    for r in records:
        r.pop('changed_works', None)
    for row, _ in sorted(kept, key=lambda rp: -int(rp[0]['year'])):
        by[row['id']].setdefault('changed_works', []).append({
            'work': row['work'].strip(), 'artist': row['artist'].strip(), 'year': int(row['year']), 'outcome': row['outcome'],
            'by': list(row['by']), 'by_name': row['by_name'].strip(),
            'steps': [{'date': s['date'], 'stage': s['stage'], 'text': s['text'].strip(), 'url': s['url']} for s in row['steps']],
            'documents': {k: row['documents'][k] for k in DOCS if (row.get('documents') or {}).get(k)},
            'sources': list(dict.fromkeys(u for u in row['sources'] if URL.match(u or '')))[:4],
        })
    json.dump(records, open(ROOT / 'institutions.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=True)
    print(f'{len(kept)} cases on {len({r["id"] for r, _ in kept})} records;', f'{len(skipped)} skipped')
    for row, p in skipped:
        print('  skipped', row.get('id'), row.get('work'), p)


if __name__ == '__main__':
    main()
