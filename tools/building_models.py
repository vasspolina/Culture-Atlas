#!/usr/bin/env python3
"""Each space's building as OpenStreetMap maps it in three dimensions, for the building view.

The street map's tiles give a building as a footprint and one height, and its parts as loose shapes snapped to the tile
grid, with no roof. OpenStreetMap itself holds more for a well-mapped building ("Simple 3D Buildings"): the outline, each
building:part with the height it starts and ends at, and the roof of each (roof:shape, roof:height, roof:direction,
roof:orientation). This asks Overpass for the building under each record's pin and the parts that stand in it, and keeps
the records where that is more than one flat box: two or more parts, or a roof that is not flat. The page draws those
from this file and every other building from the tiles, as before (index.html, "THE BUILDING AS IT IS MAPPED").

The building is the smallest one whose footprint holds the pin, or the nearest within 15 m of it (a pin deep inside a
large building is not near any of its walls, so the query asks for both). Its parts are the
building:part shapes with their middle, or half their corners, inside that footprint.

Usage: python3 tools/building_models.py [--only id,id] [--cache DIR] [--limit N]
Writes assets/buildings/<record id>.json, one file a building, so the page fetches only the open space's:
  { "o": [ring, ...], "p": [[rings, base, top, roof height, roof shape, roof direction, across], ...] }
and assets/buildings/index.json, the sorted list of the record ids that have a file.
  ring: [[lon, lat], ...] closed, six decimals, the outer ring first and any courtyards after it; metres above the ground;
  roof direction: compass degrees the roof falls toward, or null; across: 1 when the ridge runs across the long side.
With --only the records named are refreshed and the other files are kept.
Answers are cached in DIR (default: a folder in the system's temporary directory), one file per batch, so a run that
stops can be started again. Ten records a request and fifteen seconds between requests: the public Overpass servers refuse anything quicker.
"""
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = 'building-models/1'
SERVERS = ['https://overpass.openstreetmap.fr/api/interpreter', 'https://overpass.openstreetmap.fr/api/interpreter',
           'https://overpass-api.de/api/interpreter']   # the French mirror answers at once; the main server is often busy
BATCH = 10
PAUSE_S = 15           # between requests: the mirror answers 429 to anything quicker
LEVEL_M = 3.2          # a storey, where only the number of levels is mapped
DEFAULT_M = 8          # a building with neither height nor levels: the page's own default
NEAR_M = 15            # a pin just off its building still takes it
PART_REACH_M = 150     # parts are looked for this far from the outline's edge
MAX_PARTS = 400
SHAPES = {'flat', 'gabled', 'hipped', 'half-hipped', 'pyramidal', 'skillion', 'dome', 'onion', 'round', 'mansard',
          'gambrel', 'saltbox', 'cone'}
COMPASS = {k: i * 22.5 for i, k in enumerate('N NNE NE ENE E ESE SE SSE S SSW SW WSW W WNW NW NNW'.split())}

args = sys.argv[1:]


def opt(name, default=None):
    return args[args.index(name) + 1] if name in args else default


only = set(filter(None, (opt('--only') or '').split(',')))
limit = int(opt('--limit') or 0)
cache = Path(opt('--cache') or Path(tempfile.gettempdir()) / 'building-models-cache')
cache.mkdir(parents=True, exist_ok=True)


def num(v):
    """A length in metres from a tag: '12', '12.5 m', '40 ft', "40'"."""
    m = re.match(r"\s*(-?\d+(?:[.,]\d+)?)\s*(m|ft|feet|')?", str(v or ''), re.I)
    if not m:
        return None
    x = float(m.group(1).replace(',', '.'))
    return x * 0.3048 if (m.group(2) or '').lower() in ('ft', 'feet', "'") else x


def metres(ring):
    k = math.cos(math.radians(ring[0][1])) * 111320
    return [(p[0] * k, p[1] * 111320) for p in ring]


def inside(ring, lon, lat):
    hit = False
    for i in range(len(ring)):
        a, b = ring[i], ring[i - 1]
        if (a[1] > lat) != (b[1] > lat) and lon < (b[0] - a[0]) * (lat - a[1]) / (b[1] - a[1]) + a[0]:
            hit = not hit
    return hit


def area_m2(ring):
    p = metres(ring)
    return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / 2


def edge_m(ring, lon, lat):
    """Metres from a point to the nearest edge of a ring."""
    k = math.cos(math.radians(lat)) * 111320
    px, py, best = lon * k, lat * 111320, 1e9
    for i in range(1, len(ring)):
        ax, ay, bx, by = ring[i - 1][0] * k, ring[i - 1][1] * 111320, ring[i][0] * k, ring[i][1] * 111320
        dx, dy = bx - ax, by - ay
        t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy or 1)))
        best = min(best, math.hypot(px - ax - t * dx, py - ay - t * dy))
    return best


def simplify(ring, tol_m=0.25):
    """Douglas-Peucker in metres: a vertex nearer than tol_m to the line between its neighbours is dropped."""
    if len(ring) < 5:
        return ring
    pts = metres(ring)
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    far = max(range(len(pts)), key=lambda i: math.dist(pts[i], pts[0]))
    keep[far] = True
    stack = [(0, far), (far, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        (ax, ay), (bx, by) = pts[i], pts[j]
        ln = math.hypot(bx - ax, by - ay)
        best, bd = -1, tol_m
        for m in range(i + 1, j):
            d = abs((by - ay) * (pts[m][0] - ax) - (bx - ax) * (pts[m][1] - ay)) / ln if ln > 1e-9 else math.dist(pts[m], pts[i])
            if d > bd:
                best, bd = m, d
        if best >= 0:
            keep[best] = True
            stack += [(i, best), (best, j)]
    out = [ring[i] for i in range(len(ring)) if keep[i]]
    return out if len(out) >= 4 else ring


def join(ways):
    """Closed rings from a relation's member ways, joined end to end."""
    rings, pool = [], [list(w) for w in ways if len(w) >= 2]
    while pool:
        cur = pool.pop()
        while cur[0] != cur[-1]:
            for i, w in enumerate(pool):
                if w[0] == cur[-1]:
                    cur += w[1:]
                elif w[-1] == cur[-1]:
                    cur += w[-2::-1]
                elif w[-1] == cur[0]:
                    cur = w + cur[1:]
                elif w[0] == cur[0]:
                    cur = w[::-1] + cur[1:]
                else:
                    continue
                pool.pop(i)
                break
            else:
                break
        if cur[0] == cur[-1] and len(cur) >= 4:
            rings.append(cur)
    return rings


def polygons(el):
    """An element's polygons, each [outer ring, courtyard, ...] of (lon, lat)."""
    if el['type'] == 'way':
        g = [(p['lon'], p['lat']) for p in el.get('geometry') or [] if p]
        return [[g]] if len(g) >= 4 and g[0] == g[-1] else []
    outer, inner = [], []
    for m in el.get('members') or []:
        if m.get('type') != 'way' or not m.get('geometry'):
            continue
        (inner if m.get('role') == 'inner' else outer).append([(p['lon'], p['lat']) for p in m['geometry'] if p])
    polys = [[r] for r in join(outer)]
    for hole in join(inner):
        for poly in polys:
            if inside(poly[0], hole[0][0], hole[0][1]):
                poly.append(hole)
                break
    return polys


def shape_of(tags):
    s = str(tags.get('roof:shape') or '').strip().lower().replace('_', '-')
    s = {'pitched': 'gabled', 'gable': 'gabled', 'hip': 'hipped', 'lean-to': 'skillion', 'lean_to': 'skillion',
         'pyramid': 'pyramidal', 'half hipped': 'half-hipped', 'conical': 'cone'}.get(s, s)
    return s if s in SHAPES and s != 'flat' else ''


def short_side(ring):
    """The short side of the ring's box along its longest edge, in metres."""
    p = metres(ring)
    i = max(range(1, len(p)), key=lambda j: math.dist(p[j], p[j - 1]))
    dx, dy = p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]
    ln = math.hypot(dx, dy) or 1
    ux, uy = dx / ln, dy / ln
    a = [q[0] * ux + q[1] * uy for q in p]
    b = [-q[0] * uy + q[1] * ux for q in p]
    return min(max(a) - min(a), max(b) - min(b))


def spans(tags, ring, fallback):
    """base, top, roof height, roof shape, roof direction, across: from the tags, in metres above the ground."""
    shape = shape_of(tags)
    base = num(tags.get('min_height'))
    if base is None:
        lv = num(tags.get('building:min_level'))
        base = lv * LEVEL_M if lv else 0
    roof = num(tags.get('roof:height')) if shape else 0
    if shape and roof is None:
        lv, ang, side = num(tags.get('roof:levels')), num(tags.get('roof:angle')), short_side(ring)
        if lv:
            roof = lv * LEVEL_M
        elif ang and 0 < ang < 80:
            roof = math.tan(math.radians(ang)) * side / (1 if shape == 'skillion' else 2)
        elif shape in ('dome', 'onion', 'round'):
            roof = side / 2
        else:
            roof = max(1.5, min(8, side * 0.3))
    roof = max(0, roof or 0)
    top = num(tags.get('height'))
    if top is None:
        lv = num(tags.get('building:levels'))
        top = lv * LEVEL_M + roof if lv else None
    if top is None:
        top = fallback if fallback and fallback > base else base + DEFAULT_M
    if top <= base:
        return None
    roof = min(roof, top - base)
    d = str(tags.get('roof:direction') or '').strip().upper()
    direction = COMPASS[d] if d in COMPASS else num(d)
    across = 1 if str(tags.get('roof:orientation') or '').strip().lower() == 'across' else 0
    return [round(base, 1), round(top, 1), round(roof, 1), shape if roof > 0 else '', None if direction is None else round(direction % 360), across]


def fetch(url, q):
    """The reply as text. curl where there is one: urllib's replies from these servers were often cut short."""
    if shutil.which('curl'):
        r = subprocess.run(['curl', '-s', '-m', '180', '-A', UA, '-w', '\n%{http_code}', '--data-urlencode', 'data=' + q, url],
                           capture_output=True, text=True, timeout=200)
        body, _, code = r.stdout.rpartition('\n')
        if code != '200':
            raise RuntimeError('HTTP ' + code)
        return body
    req = urllib.request.Request(url, data=urllib.parse.urlencode({'data': q}).encode(), headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=180) as resp:
        return resp.read().decode('utf-8')


def ask(batch):
    """For each pin: the buildings that hold it or stand within 30 m, and every building:part near those buildings."""
    q = '[out:json][timeout:120];('
    for r in batch:
        at = f"{r['lat']:.6f},{r['lon']:.6f}"
        q += (f'is_in({at})->.a;wr(pivot.a)["building"]->.b;wr(around:{NEAR_M + 15},{at})["building"]->.c;(.b;.c;)->.b;'
              f'.b;wr(around.b:{PART_REACH_M})["building:part"];')
    q += ');out body geom;'
    name = cache / (hashlib.sha1(q.encode()).hexdigest()[:16] + '.json')
    if name.exists():
        return json.load(open(name, encoding='utf-8'))
    for attempt in range(10):
        url = SERVERS[attempt % len(SERVERS)]
        try:
            d = json.loads(fetch(url, q))
            if 'elements' in d and not str(d.get('remark') or '').startswith('runtime error'):
                json.dump(d, open(name, 'w', encoding='utf-8'), separators=(',', ':'))
                time.sleep(PAUSE_S)
                return d
            print('  ', url.split('/')[2], d.get('remark'), file=sys.stderr)
            time.sleep(PAUSE_S)
        except Exception as e:
            print('  ', url.split('/')[2], str(e)[:80], file=sys.stderr)
            time.sleep(75 if '429' in str(e) else PAUSE_S * 2)   # told to slow down: wait out the server's minute
    return None


def rounded(ring):
    return [[round(p[0], 6), round(p[1], 6)] for p in simplify(ring)]


def model(rec, elements):
    lon, lat = rec['lon'], rec['lat']
    held, near = None, None
    for el in elements:
        t = el.get('tags') or {}
        if t.get('building') in (None, 'no') or t.get('location') == 'underground':
            continue
        for poly in polygons(el):
            if inside(poly[0], lon, lat) and not any(inside(h, lon, lat) for h in poly[1:]):
                a = area_m2(poly[0])
                if not held or a < held[0]:
                    held = (a, el, poly)
            else:
                d = edge_m(poly[0], lon, lat)
                if d <= NEAR_M and (not near or d < near[0]):
                    near = (d, el, poly)
    pick = held or near
    if not pick:
        return None
    _, outline, poly = pick
    tags = outline.get('tags') or {}
    whole = spans(tags, poly[0], None)
    if not whole:
        return None
    parts = []
    for el in elements:
        t = el.get('tags') or {}
        if t.get('building:part') in (None, 'no') or t.get('location') == 'underground' or el is outline:
            continue
        for pp in polygons(el):
            ring = pp[0][:-1]
            cx, cy = sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)
            if not (inside(poly[0], cx, cy) or sum(inside(poly[0], p[0], p[1]) for p in ring) * 2 >= len(ring)):
                continue
            s = spans(t, pp[0], whole[1])
            if s:
                parts.append([[rounded(r) for r in pp]] + s)
    parts = parts[:MAX_PARTS]
    covered = sum(area_m2(p[0][0]) for p in parts if p[1] < 1) if parts else 0
    # Where parts are mapped they are the building and the outline is only its ground (the 3D mapping's own rule). Where they
    # cover less than half of it (one tower mapped on a plain block), the outline stands too, as the block.
    if not parts or covered < area_m2(poly[0]) * 0.5:
        parts.insert(0, [[rounded(r) for r in poly]] + whole)
    if len(parts) < 2 and not parts[0][4]:
        return None   # one flat box: the tiles already say as much
    return {'o': [rounded(r) for r in poly], 'p': parts}


def main():
    records = [r for r in json.load(open(ROOT / 'institutions.json', encoding='utf-8'))
               if r.get('id') and isinstance(r.get('lat'), (int, float)) and isinstance(r.get('lon'), (int, float))]
    if only:
        records = [r for r in records if r['id'] in only]
    if limit:
        records = records[:limit]

    dest = ROOT / 'assets' / 'buildings'
    dest.mkdir(exist_ok=True)
    index = dest / 'index.json'
    have = set(json.load(open(index, encoding='utf-8'))) if index.exists() else set()
    # Buildings drawn by hand (tools/buildings_by_hand.py) are left as they are: not asked for, not overwritten, not removed.
    by_hand = dest / 'by_hand.json'
    kept = set(json.load(open(by_hand, encoding='utf-8'))) if by_hand.exists() else set()
    records = [r for r in records if r['id'] not in kept]
    have |= kept
    asked, failed = set(), 0
    for at in range(0, len(records), BATCH):
        batch = records[at:at + BATCH]
        d = ask(batch)
        if d is None:
            failed += len(batch)
            print(f'  no answer for {[r["id"] for r in batch]}', file=sys.stderr)
            continue
        for r in batch:
            asked.add(r['id'])
            m = model(r, d['elements'])
            f = dest / (r['id'] + '.json')
            if m:
                json.dump(m, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
                have.add(r['id'])
            else:
                have.discard(r['id'])
                if f.exists():
                    f.unlink()
        print(f'{min(at + BATCH, len(records))}/{len(records)} asked, {len(have)} kept', file=sys.stderr, flush=True)

    if not only and not limit and not failed:
        # A whole run: a file whose record is gone from the atlas goes too.
        for f in dest.glob('*.json'):
            if f.name not in ('index.json', 'by_hand.json') and f.stem not in asked and f.stem not in kept:
                f.unlink()
                have.discard(f.stem)
    json.dump(sorted(have), open(index, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    size = sum(f.stat().st_size for f in dest.glob('*.json')) // 1024
    print(f'{len(have)} buildings in {dest.relative_to(ROOT)}/ ({size} KB); {failed} records got no answer')


if __name__ == '__main__':
    main()
