#!/usr/bin/env python3
"""Build assets/intro-page-data.js, the data of the front page (intro.html).

The front page shows a space of the day, "Did you know", the latest reports, "On this day" and the
flags. institutions.json is 19 MB, too large for a page
that only shows a few records, so this script picks the fields that page needs and writes them as
one small script. Every line on the page is text from the records, unchanged.

Run from the repository root after institutions.json changes:
    python3 tools/build_intro_page.py
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'institutions.json'
OUT = ROOT / 'assets' / 'intro-page-data.js'

# Two spellings of the same flag in the records.
FLAG_SAME = {'sponsor dropped': 'Sponsor dropped under pressure', 'forced labour': 'Forced or exploited labour'}
DATE = re.compile(r'^(\d{4})-(\d{2})-(\d{2})$')


def place(x):
    return ', '.join(p for p in (x.get('city'), x.get('country')) if p)


def first(lst):
    return lst[0] if isinstance(lst, list) and lst and isinstance(lst[0], str) else ''


def main():
    data = json.loads(SRC.read_text())
    open_spaces = [x for x in data if not x.get('year_closed')]

    flags = Counter()
    for x in data:
        for f in x.get('flags') or []:
            flags[FLAG_SAME.get(f, f)] += 1

    featured, dyk, reports = [], [], []
    for x in open_spaces:
        d = x.get('details') or {}
        verdict = d.get('funding_verdict') or ''
        lead = x.get('highlight') or first(d.get('overview'))
        if x.get('highlight') and verdict:
            featured.append({
                'name': x['name'], 'place': place(x), 'founded': x.get('year_founded'),
                'lead': lead, 'more': first(d.get('overview')) if first(d.get('overview')) != lead else '',
                'verdict': verdict, 'flags': [FLAG_SAME.get(f, f) for f in x.get('flags') or []],
            })
        for rf in d.get('red_flags') or []:
            if isinstance(rf, dict) and rf.get('heading') and rf.get('points'):
                p = rf['points'][0]
                if isinstance(p, str) and 40 <= len(p) <= 260:
                    dyk.append({'name': x['name'], 'heading': rf['heading'], 'point': p})
        for g in (x.get('gossip_data') or {}).get('gossip') or []:
            m = DATE.match(g.get('when') or '')
            # Only what the records hold as confirmed or settled; talk, denials and stale items stay in Gossip mode.
            if not m or g.get('status') not in ('confirmed', 'resolved') or not g.get('headline'):
                continue
            reports.append({'name': x['name'], 'headline': g['headline'], 'when': g['when'],
                            'where': g.get('where') or '', 'url': (g.get('urls') or [''])[0]})

    featured.sort(key=lambda r: r['name'])
    dyk.sort(key=lambda r: (r['name'], r['heading']))
    reports.sort(key=lambda r: r['when'], reverse=True)

    on_day = {}
    for r in reports:
        on_day.setdefault(r['when'][5:], []).append(r)

    out = {
        'stats': {
            'spaces': len(open_spaces),
            'countries': len({x.get('country') for x in open_spaces if x.get('country')}),
            'flagged': sum(1 for x in open_spaces if x.get('flags')),
            'reports': len(reports),
        },
        'flags': flags.most_common(),
        'featured': featured,
        'dyk': dyk,
        'news': reports[:12],
        'onDay': on_day,
        # Every open space as [name, place, tier, grade, number of flags], for the necklace covers, whose beads are the
        # map's pixel glyphs in the space's grade colour and tier outline.
        'beads': [[x['name'], place(x), x.get('tier') or '', x.get('grade') or 0, len(x.get('flags') or [])]
                  for x in sorted(open_spaces, key=lambda x: x['name'])],
    }
    body = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
    OUT.write_text('// Built by tools/build_intro_page.py from institutions.json; do not edit by hand.\n'
                   'window.INTRO_PAGE = ' + body + ';\n')
    print(f'{OUT.relative_to(ROOT)}: {OUT.stat().st_size // 1024} KB, {len(featured)} featured, '
          f'{len(dyk)} facts, {len(reports)} dated reports on {len(on_day)} days')


if __name__ == '__main__':
    main()
