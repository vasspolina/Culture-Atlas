#!/usr/bin/env python3
"""The funders' head offices as buildings, for the building view: the museums' method, on the points office_points.py found.

Each office is drawn from, in this order:
  1. tools/by_hand_offices/<slug>.py, a drawing by hand, with draw(h) as tools/buildings_by_hand.py describes it;
  2. the building OpenStreetMap maps at the address (tools/building_models.py), its parts and roofs;
  3. nothing here: the page then stands the street tiles' own outline and height, as it does for a museum.
A flat roof gets a parapet, a rim a metre wide and a metre high, so its edge is two parallel lines. A building OpenStreetMap maps in many
parts keeps its own roof line.
A plain block (at most three parts) whose storeys OpenStreetMap counts is drawn storey by storey, a line round the building at
each floor. The count is the mapped one,
or a published one in data/office_storeys.json, never a guess from the height; over 24 storeys a line stands for every second or third floor, so a tower does not go black.
A building mapped as a home is not drawn and its point is dropped (tools/office_points.py says why), except a public body's or one
the map marks as an office: Arts Council England has a floor of a building in Manchester mapped as apartments.

Usage: python3 tools/office_buildings.py [--no-ask]            write every office; --no-ask: only answers already kept
       python3 tools/office_buildings.py --plain              only the plain blocks and the offices that are new or have moved;
                                                              every other drawing is left as it is
       python3 tools/office_buildings.py --check SLUG [PNG]    one office, checked, with a picture
Writes assets/offices/<slug>.json (the museums' form) and assets/offices/index.json:
  [{"s": slug, "n": name, "k": kind, "c": city, "a": address, "lat", "lon", "m": 1 when it has a file, "keys": [funding keys]}, ...]
"""
import json
import math
import re
import runpy
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import building_models as bm      # noqa: E402
import buildings_by_hand as hand  # noqa: E402
import office_points as op        # noqa: E402

bm.SERVERS = bm.SERVERS[::-1]     # the main server first: on 27 Dec 2026 the French mirror let every request run out
bm.SERVERS.insert(1, 'https://overpass.private.coffee/api/interpreter')     # both others refused on 29 Dec 2026
ROOT = op.ROOT
DEST = ROOT / 'assets' / 'offices'
HAND = ROOT / 'tools' / 'by_hand_offices'
STOREYS = ROOT / 'data' / 'office_storeys.json'  # storeys from another source, where the map has no count: {slug: {n, s}}
HOMES = {'house', 'detached', 'residential', 'apartments', 'semidetached_house', 'terrace', 'bungalow', 'farm'}
RIM_M, RIM_H = 1.0, 1.0
RIM_MIN_M2, RIM_MAX_PARTS = 150, 14
PLAIN_PARTS, FLOOR_LINES, STOREY_M = 3, 24, (2.4, 7.0)


def slug(o):
    t = unicodedata.normalize('NFKD', o['n'].replace('ø', 'o').replace('ł', 'l').replace('ß', 'ss')).encode('ascii', 'ignore').decode().lower()
    c = unicodedata.normalize('NFKD', o['c']).encode('ascii', 'ignore').decode().lower()
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-') or re.sub(r'[^a-z0-9]+', '-', o['key'].lower()).strip('-')
    return (t[:60].strip('-') + '-' + re.sub(r'[^a-z0-9]+', '-', c).strip('-')).strip('-')


def inset(ring, d):
    """The ring drawn in by d metres, corner by corner; None where it is too narrow for that."""
    lat = ring[0][1]
    kx, ky = math.cos(math.radians(lat)) * 111320, 111320
    p = [(q[0] * kx, q[1] * ky) for q in ring[:-1]]
    n = len(p)
    if n < 3:
        return None
    if sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(n)) < 0:
        p.reverse()
    out = []
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = p[i - 1], p[i], p[(i + 1) % n]
        l1, l2 = math.hypot(bx - ax, by - ay), math.hypot(cx - bx, cy - by)
        if l1 < 1e-6 or l2 < 1e-6:
            return None
        n1, n2 = (-(by - ay) / l1, (bx - ax) / l1), (-(cy - by) / l2, (cx - bx) / l2)
        dot = 1 + n1[0] * n2[0] + n1[1] * n2[1]
        if dot < 0.3:            # a spike: the inner corner would run far away
            return None
        out.append((bx + (n1[0] + n2[0]) * d / dot, by + (n1[1] + n2[1]) * d / dot))
    # Every inner side still runs the way its outer side does, or the shape has folded over itself.
    for i in range(n):
        a, b, u, v = p[i - 1], p[i], out[i - 1], out[i]
        if (b[0] - a[0]) * (v[0] - u[0]) + (b[1] - a[1]) * (v[1] - u[1]) <= 0:
            return None
    r = [[round(x / kx, 6), round(y / ky, 6)] for x, y in out]
    return r + [r[0]]


def with_parapets(m):
    parts = m['p']
    if len(parts) > RIM_MAX_PARTS:
        return m
    out = []
    for q in parts:
        rings, base, top, roof, shape = q[0], q[1], q[2], q[3], q[4]
        area = bm.area_m2(rings[0])
        # Built over: another part stands on this one's roof and covers most of it.
        over = any(o is not q and o[1] <= top + 0.1 and o[2] > top + 0.1 and bm.area_m2(o[0][0]) > area * 0.6
                   and bm.inside(rings[0], sum(p[0] for p in o[0][0][:-1]) / (len(o[0][0]) - 1), sum(p[1] for p in o[0][0][:-1]) / (len(o[0][0]) - 1)) for o in parts)
        inner = inset(rings[0], RIM_M) if len(rings) == 1 and not roof and shape in ('', 'flat') and area >= RIM_MIN_M2 and top - base > 3 and not over else None
        if not inner:
            out.append(q)
            continue
        out.append([rings, base, round(top - RIM_H, 1), 0, '', None, 0])
        out.append([[rings[0], inner], round(top - RIM_H, 1), top, 0, '', None, 0])
    return {**m, 'p': out}


def storeys_mapped(m, elements):
    """How many storeys OpenStreetMap counts in the building the model was made from, or None."""
    for el in elements:
        t = el.get('tags') or {}
        if t.get('building') and any(bm.rounded(p[0]) == m['o'][0] for p in bm.polygons(el)):
            n = re.match(r'\s*(\d+)', str(t.get('building:levels') or ''))
            return int(n.group(1)) if n else None
    return None


def with_storeys(m, count):
    """A plain block cut at each floor; the parapet and the roof keep their own lines."""
    if not count or count < 2:
        return m
    walls = max(q[2] - q[3] for q in m['p'])
    storey = walls / count
    if not STOREY_M[0] <= storey <= STOREY_M[1]:       # the height and the count are of two different things
        return m
    out = []
    for q in m['p']:
        rings, base, top, roof = q[0], q[1], q[2], q[3]
        n = round((top - roof - base) / storey)
        n = math.ceil(n / math.ceil(n / FLOOR_LINES)) if n else 0
        if n < 2:
            out.append(q)
            continue
        cuts = [round(base + (top - roof - base) * i / n, 1) for i in range(n + 1)]
        out += [[rings, a, b, 0, '', None, 0] for a, b in zip(cuts[:-2], cuts[1:-1])]
        out.append([rings, cuts[-2], *q[2:]])
    return {**m, 'p': out}


class OfficeHand(hand.Hand):
    def __init__(self, o, mapped):
        self.id, self.pin, self.mapped, self.part = o['s'], (o['lat'], o['lon']), mapped, hand.part

    def load(self, name):
        return json.load(open(HAND / 'mapped' / name, encoding='utf-8'))


def entries():
    """The offices that have a point, one for each building a body has, with every funding key that leads to it."""
    points = json.load(open(op.OUT, encoding='utf-8'))
    points.update(json.load(open(op.FIXES, encoding='utf-8')))
    keep = json.load(open(ROOT / 'tools' / 'hq_keep.json', encoding='utf-8'))     # bodies on the map that no museum names
    by, slugs = {}, {}
    for n, k, o, a in op.offices():
        pt = points.get(op.slot(o, a)) or {}
        if 'lat' not in pt or (not n and k not in keep) or (o['co'] in ('USA', 'US', 'United States', 'Germany') and not op.same_postcode(a, pt.get('name'))):
            continue
        o = {**o, 'key': k}
        s = slug(o)
        e = by.get(s)
        if not e:
            e = by[s] = {'s': s, 'n': o['n'], 'k': o['k'], 'c': o['c'], 'a': a, 'lat': pt['lat'], 'lon': pt['lon'], 'keys': [],
                          'public': o['k'] == 'gov' or str(pt.get('as')).startswith(('office/', 'amenity/'))}
        for key in [k, *o.get('also', [])]:
            if key not in e['keys']:
                e['keys'].append(key)
    return list(by.values())


def mapped(o, elements):
    """What OpenStreetMap maps at the point: (model or None, is it a home)."""
    for el in elements:             # a height too low for its own storeys (Tainan's city hall: 16 in 6 m) is a slip: the count stands
        t = el.get('tags') or {}
        h, n = bm.num(t.get('height')), bm.num(t.get('building:levels'))
        if h and n and h / n < 2:
            del t['height']
    near = [el for el in elements if (el.get('tags') or {}).get('building')]
    told = (json.load(open(STOREYS, encoding='utf-8')).get(o['s']) or {}).get('n')
    for el in near if told else []:      # no height and no count on the map: the published count gives both
        if not any(el['tags'].get(t) for t in ('height', 'building:levels')) and any(bm.inside(p[0], o['lon'], o['lat']) for p in bm.polygons(el)):
            el['tags']['building:levels'] = str(told)
    for el in near:
        for poly in bm.polygons(el):
            if bm.inside(poly[0], o['lon'], o['lat']) and el['tags']['building'] in HOMES and not o['public']:
                return None, True
    m = bm.model(o, elements)
    if m:
        return {**m, 'n': storeys_mapped(m, elements)}, False
    # One flat box is kept here, unlike a museum's, where its height is mapped: the address says which building it is, and it takes a parapet.
    best = None
    for el in near:
        if not any(el['tags'].get(t) for t in ('height', 'building:levels')):
            continue
        for poly in bm.polygons(el):
            if bm.inside(poly[0], o['lon'], o['lat']) and (best is None or bm.area_m2(poly[0]) < bm.area_m2(best[0][0])):
                best = (poly, bm.spans(el['tags'], poly[0], None))
    if best and best[1]:
        rings = [bm.rounded(r) for r in best[0]]
        m = {'o': rings, 'p': [[rings] + best[1]]}
        return {**m, 'n': storeys_mapped(m, elements)}, False
    return None, False


def build(o, m):
    for q in (m or {}).get('p', []):
        q[4] = {'saltbox': 'gabled', 'gambrel': 'gabled'}.get(q[4], q[4])     # the nearest roof the page draws
    f = HAND / (o['s'] + '.py')
    if f.exists():
        return with_parapets(runpy.run_path(str(f))['draw'](OfficeHand(o, m)))
    if not m:
        return None
    n = m.pop('n', None) or (json.load(open(STOREYS, encoding='utf-8')).get(o['s']) or {}).get('n')
    return with_storeys(with_parapets(m), n if len(m['p']) <= PLAIN_PARTS else None)


def answered(es):
    """The offices whose building is in an answer already kept: {slug: the answer}. A batch is kept under its own pins, so
    one address more would otherwise ask for every batch after it again."""
    out = {}
    for f in bm.cache.glob('*.json'):
        try:
            d = json.load(open(f, encoding='utf-8'))
            shapes = [(poly[0], min(p[0] for p in poly[0]), max(p[0] for p in poly[0]), min(p[1] for p in poly[0]), max(p[1] for p in poly[0]))
                      for el in d['elements'] if (el.get('tags') or {}).get('building') for poly in bm.polygons(el)]
        except (ValueError, KeyError, TypeError):
            continue
        for o in es:
            if o['s'] not in out and any(a <= o['lon'] <= b and c <= o['lat'] <= e and bm.inside(r, o['lon'], o['lat']) for r, a, b, c, e in shapes):
                out[o['s']] = d
    return out


def main():
    es = entries()
    if '--check' in sys.argv:
        i = sys.argv.index('--check')
        o = next(e for e in es if e['s'] == sys.argv[i + 1])
        d = answered([o]).get(o['s']) or bm.ask([o])
        m = build(o, mapped(o, d['elements'])[0] if d else None)
        if not m:
            sys.exit('no drawing: the street tiles draw it')
        bad = hand.check(o, m)
        print(o['s'], len(m['p']), 'parts, tallest', max(q[2] for q in m['p']), *['WRONG: ' + b for b in bad], sep='\n  ')
        if len(sys.argv) > i + 2:
            hand.picture(o, m, sys.argv[i + 2])
        sys.exit(1 if bad else 0)
    DEST.mkdir(exist_ok=True)
    out, wrote, homes, unasked = [], set(), 0, 0
    if '--no-ask' in sys.argv:
        bm.fetch = lambda *a: (_ for _ in ()).throw(RuntimeError('not asking'))
        bm.time = type('T', (), {'sleep': staticmethod(lambda s: None)})
    whole = es
    if '--plain' in sys.argv:
        old = {o['s']: o for o in json.load(open(DEST / 'index.json', encoding='utf-8'))}
        parts = {f.stem: len(json.load(open(f, encoding='utf-8'))['p']) for f in DEST.glob('*.json') if f.stem != 'index'}
        fixed = {(p.get('lat'), p.get('lon')) for p in json.load(open(op.FIXES, encoding='utf-8')).values()}
        es = [o for o in whole if (o['s'] in old and 0 < parts.get(o['s'], 0) <= 2) or (HAND / (o['s'] + '.py')).exists()
              or (o['s'] not in old and (o['lat'], o['lon']) in fixed)
              or (o['s'] in old and (o['lat'], o['lon']) != (old[o['s']]['lat'], old[o['s']]['lon']))]
        asked = {o['s'] for o in es}
        for o in whole:
            if o['s'] in old and o['s'] not in asked:
                out.append({**{k: v for k, v in o.items() if k not in ('keys', 'public')}, **({'m': 1} if o['s'] in parts else {}), 'keys': o['keys']})
                wrote |= {o['s']} & set(parts)
    kept = answered(es)
    print(len(kept), 'of', len(es), 'answered before', file=sys.stderr, flush=True)
    new = [o for o in es if o['s'] not in kept]
    todo = [[o] for o in es if o['s'] in kept] + [new[i:i + bm.BATCH] for i in range(0, len(new), bm.BATCH)]
    count = 0
    for batch in todo:
        count += len(batch)
        d = kept[batch[0]['s']] if batch[0]['s'] in kept else bm.ask(batch)
        for o in batch:
            m = None
            if d is None:
                unasked += 1
                was = old.get(o['s']) if '--plain' in sys.argv else None
                if was and (was['lat'], was['lon']) == (o['lat'], o['lon']) and o['s'] in parts:     # still plain; asked again next time
                    m = json.load(open(DEST / (o['s'] + '.json'), encoding='utf-8'))
                    m['kept'] = True
            else:
                m, home = mapped(o, d['elements'])
                if home:
                    homes += 1
                    continue
            m = m if m and m.pop('kept', None) else build(o, m)
            if m:
                bad = hand.check(o, m)
                if bad:
                    print(o['s'], '; '.join(bad), file=sys.stderr)
                    m = None
            if m:
                json.dump(m, open(DEST / (o['s'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
                wrote.add(o['s'])
            out.append({**{k: v for k, v in o.items() if k not in ('keys', 'public')}, **({'m': 1} if m else {}), 'keys': o['keys']})
        if batch[0]['s'] not in kept:
            print(f'{count}/{len(es)}, {len(wrote)} drawn', file=sys.stderr, flush=True)
    for f in DEST.glob('*.json'):
        if f.stem != 'index' and f.stem not in wrote:
            f.unlink()
    order = {o['s']: i for i, o in enumerate(whole)}
    out.sort(key=lambda o: order[o['s']])
    (DEST / 'index.json').write_text('[\n' + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n]\n', encoding='utf-8')
    print(f'{len(out)} offices placed, {len(wrote)} with a drawing; {homes} homes left out; {unasked} not asked yet')


if __name__ == '__main__':
    main()
