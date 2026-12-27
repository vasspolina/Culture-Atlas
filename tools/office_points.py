#!/usr/bin/env python3
"""Where each funder's head office stands, to the building, for the building view.

assets/hq.json sets a funder at its city. The building view needs the door: this asks Nominatim (OpenStreetMap) for the
address on record and keeps the answer only when it is a building or a house number, within 40 km of the city. An answer
that is only a street or a district is written down as such and never used, since the wrong building would be drawn.
Private people have no point: an office of kind 'Individual donor', a family's or a person's, is left out, so the map
never closes in on somebody's home.

Usage: python3 tools/office_points.py [--limit N]     the most-named funders first; one request a second; resumes
Writes data/office_points.json: {"<address>|<city>|<country>": {"lat","lon","as","name"} or {"miss": why}}.
"""
import collections
import json
import math
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'data' / 'office_points.json'
EXTRA = ROOT / 'data' / 'office_addresses.json'     # addresses added by hand, with their sources: {office key: {a, s}}
FIXES = ROOT / 'data' / 'office_point_fixes.json'      # points set by hand where the lookup found a neighbour: {slot: {lat, lon, why}}
UA = 'building-models/1'
FAR_KM = 40
HOMES = {'residential', 'detached', 'apartments', 'semidetached_house', 'terrace', 'bungalow', 'farm'}   # building types nobody is sent to
CO = {'UK': 'United Kingdom', 'USA': 'United States', 'US': 'United States', 'Czechia': 'Czech Republic'}
PRIVATE = re.compile(r'\bfamily\b|\bindividual\b|\bcollector|\bestate of\b', re.I)


def private(o):
    return bool(PRIVATE.search(o.get('kindLabel') or '') or PRIVATE.search(o['n']))


def offices():
    """Every office that may have a point: (museums that name it, key, office, address), the most-named first."""
    orgs = json.load(open(ROOT / 'assets' / 'hq.json', encoding='utf-8'))['org']
    named = collections.defaultdict(set)
    for r in json.load(open(ROOT / 'assets' / 'money-maps.json', encoding='utf-8')):
        for n in r['nodes']:
            if len(n) > 5 and n[5]:
                named[n[5]].add(r['id'])
    extra = json.load(open(EXTRA, encoding='utf-8')) if EXTRA.exists() else {}
    country = lambda o: CO.get(o['co'], o['co'])
    # One body can sit under several keys, some with no address: they share the one that is on record in the same city.
    shared = {}
    for k, o in orgs.items():
        a = (extra.get(k) or {}).get('a') or o.get('a')
        if a and re.search(r'\d', a):
            shared.setdefault((o['n'], o['c'], country(o)), a)
    out = []
    for k, o in orgs.items():
        a = (extra.get(k) or {}).get('a') or (o.get('a') if re.search(r'\d', o.get('a') or '') else None) or shared.get((o['n'], o['c'], country(o)))
        if a and not private(o):
            out.append((len(set().union(*(named[x] for x in [k, *o.get('also', [])]))), k, o, a))
    return sorted(out, key=lambda x: (-x[0], x[1]))


def slot(o, a):
    return f"{a}|{o['c']}|{CO.get(o['co'], o['co'])}"


def same_postcode(a, found):
    """False where the address and the place found both carry a postcode of five figures and the first three differ: 411 Fifth
    Avenue in New York (10016) was found in Pelham (10803). A country's own way of writing it is left alone otherwise."""
    p, q = (re.findall(r'(?<!\d)\d{5}(?!\d)', t or '') for t in (a, found))
    return not p or not q or any(x[:3] == y[:3] for x in p for y in q)


def km(a, b, c, d):
    k = math.cos(math.radians(a)) * 111.32
    return math.hypot((d - b) * k, (c - a) * 111.32)


def tidy(a):
    """The street and number: no floor, suite, room or post box."""
    a = re.sub(r'\b(?:p\.?\s?o\.?\s*box|postfach|cs|bp)\s*[\d ]+', '', a, flags=re.I)
    keep = [x.strip() for x in a.split(',') if x.strip() and not re.search(r'\b(?:floor|fl\.?|suite|ste\.?|level|room|unit|étage|piso|planta|andar)\b', x, re.I)]
    return ', '.join(keep)


def ask(q):
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'jsonv2', 'limit': 4, 'addressdetails': 1})
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=30) as r:
        d = json.load(r)
    time.sleep(1.1)
    return d


def find(o, a):
    t = tidy(a)
    street = next((x.strip() for x in t.split(',') if re.search(r'\d', x) and re.search(r'[^\W\d]{3}', x)), t)
    tries = list(dict.fromkeys([t if o['c'].lower() in t.lower() else f"{t}, {o['c']}", f"{street}, {o['c']}, {CO.get(o['co'], o['co'])}"]))
    why = 'nothing found'
    for q in tries:
        for h in ask(q):
            lat, lon = float(h['lat']), float(h['lon'])
            if km(o['lat'], o['lon'], lat, lon) > FAR_KM:
                why = 'only far from the city'
                continue
            if h.get('category') in ('highway', 'boundary', 'place', 'landuse', 'natural', 'waterway', 'railway') and h.get('type') != 'house':
                why = 'only the street or district'
                continue
            if not (h.get('address') or {}).get('house_number') and h.get('category') != 'building':
                why = 'a place with no number'
                continue
            if h.get('type') in HOMES:
                why = 'a home'
                continue
            return {'lat': round(lat, 6), 'lon': round(lon, 6), 'as': f"{h.get('category')}/{h.get('type')}", 'name': h['display_name'][:120]}
    return {'miss': why}


def main():
    limit = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    done = json.load(open(OUT, encoding='utf-8')) if OUT.exists() else {}
    todo = list(dict.fromkeys(s for s in ((slot(o, a), k) for _, k, o, a in offices()) if s[0] not in done))
    by = {k: (o, a) for _, k, o, a in offices()}
    seen, n = set(), 0
    for s, k in todo:
        if s in seen or (limit is not None and n >= limit):
            continue
        seen.add(s)
        try:
            done[s] = find(*by[k])
        except Exception as e:      # noqa: BLE001  a refused or cut-off request is tried again on the next run
            print(s, e, file=sys.stderr)
            time.sleep(20)
            continue
        n += 1
        if n % 20 == 0:
            save(done)
            print(n, 'asked;', sum('lat' in v for v in done.values()), 'placed', flush=True)
    save(done)
    print(len(done), 'addresses,', sum('lat' in v for v in done.values()), 'placed')


def save(done):
    OUT.write_text('{\n' + ',\n'.join(json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(done[k], ensure_ascii=False) for k in sorted(done)) + '\n}\n', encoding='utf-8')


if __name__ == '__main__':
    main()
