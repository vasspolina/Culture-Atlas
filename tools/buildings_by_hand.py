#!/usr/bin/env python3
"""Buildings drawn by hand, for the building view, where OpenStreetMap's own mapping is too plain to draw from.

tools/building_models.py takes each space's building as OpenStreetMap maps it. Many landmark buildings are mapped there
as one flat block (the Guggenheim in New York: no rotunda) or at one height (the Louvre: 9.6 m, no pyramid), and the
building view then shows a box. Such a building is described here instead, in metres, from photographs and published
dimensions: one file each, tools/by_hand/<record id>.py, with a function draw(h) that returns
    {'o': outline rings, 'p': parts, 'v': bearing the camera looks along when the building opens, 'g': its mark}
in the form of the mapped ones (assets/buildings/<record id>.json). `h` gives the file what it needs:
    h.pin                    (lat, lon) the drawing was measured from: the record's pin when it was drawn (by_hand/pins.json)
    h.site(bearing)          a frame in metres at the pin (or h.site(bearing, lat, lon)): .at .ring .box .circle .arc .inset .slope
    h.part(ring, base, top, roof=0, shape='')    one part; roof is the roof's height, inside base..top
    h.mapped                 what OpenStreetMap maps (tools/by_hand/mapped/<id>.json: {'o', 'p'}), or None
    h.load(name)             a JSON file kept beside it in tools/by_hand/mapped/
Roof shapes the page draws: flat, gabled, hipped, half-hipped, pyramidal, cone, skillion, mansard, round, dome, onion.
A mark is rows of cells, top row first, '#' filled, at most 11 by 11.

The ids are added to assets/buildings/index.json and listed in assets/buildings/by_hand.json, which building_models.py
reads so that it neither overwrites nor removes these files.

Usage: python3 tools/buildings_by_hand.py                    write every hand-drawn building
       python3 tools/buildings_by_hand.py --skip ID,ID       the same, leaving some out
       python3 tools/buildings_by_hand.py --check ID [PNG]   build one in memory, check it, print it; PNG: a picture of it
"""
import json
import math
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / 'assets' / 'buildings'
HAND = ROOT / 'tools' / 'by_hand'
PINS = HAND / 'pins.json'     # record id: the pin its drawing was measured from
SHAPES = {'', 'flat', 'gabled', 'hipped', 'half-hipped', 'pyramidal', 'cone', 'skillion', 'mansard', 'round', 'dome', 'onion'}


class Site:
    """A local frame in metres: `along` runs with the bearing given, `out` runs square to it, to its right."""

    def __init__(self, lat, lon, bearing):
        self.lat, self.lon = lat, lon
        b = math.radians(bearing)
        self.u = (math.sin(b), math.cos(b))     # along, as (east, north)
        self.v = (math.cos(b), -math.sin(b))    # out
        self.k = math.cos(math.radians(lat)) * 111320

    def at(self, along, out):
        e, n = along * self.u[0] + out * self.v[0], along * self.u[1] + out * self.v[1]
        return [round(self.lon + e / self.k, 6), round(self.lat + n / 111320, 6)]

    def of(self, lonlat):
        """The other way: (along, out) of a [lon, lat]."""
        e, n = (lonlat[0] - self.lon) * self.k, (lonlat[1] - self.lat) * 111320
        return (e * self.u[0] + n * self.u[1], e * self.v[0] + n * self.v[1])

    def ring(self, pts):
        r = [self.at(a, o) for a, o in pts]
        return r + [r[0]]

    def box(self, a0, a1, o0, o1):
        return self.ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def inset(self, pts, d):
        """The corners drawn in by d metres, corner by corner, as (along, out)."""
        n, turn = len(pts), 1 if sum(pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1] for i in range(len(pts))) > 0 else -1
        def inward(p, q):
            size = math.hypot(q[0] - p[0], q[1] - p[1])
            return -(q[1] - p[1]) / size * turn, (q[0] - p[0]) / size * turn
        out = []
        for i in range(n):
            a, b = inward(pts[i - 1], pts[i]), inward(pts[i], pts[(i + 1) % n])
            f = d / (1 + a[0] * b[0] + a[1] * b[1])
            out.append((pts[i][0] + (a[0] + b[0]) * f, pts[i][1] + (a[1] + b[1]) * f))
        return out

    def slope(self, edge, line, low, high):
        """A roof plane over the ground between two level lines: `low` metres high along `edge`, `high` along `line`."""
        (a, b), (c, d) = edge, line
        q = part(self.ring([a, b, d, c]), low, high, round(high - low, 2), 'skillion')
        size = math.hypot(b[0] - a[0], b[1] - a[1])
        n = ((b[1] - a[1]) / size, -(b[0] - a[0]) / size)
        if n[0] * (c[0] - a[0]) + n[1] * (c[1] - a[1]) > 0:
            n = (-n[0], -n[1])
        east, north = n[0] * self.u[0] + n[1] * self.v[0], n[0] * self.u[1] + n[1] * self.v[1]
        q[5] = round(math.degrees(math.atan2(east, north)) % 360, 1)      # the bearing it falls towards
        return q

    def front(self, p, q, inside):
        """Boxes along the wall from p to q: give metres from p, and metres out from the wall, away from the point `inside`."""
        size = math.hypot(q[0] - p[0], q[1] - p[1])
        u = ((q[0] - p[0]) / size, (q[1] - p[1]) / size)
        n = (u[1], -u[0])
        if n[0] * (inside[0] - p[0]) + n[1] * (inside[1] - p[1]) > 0:
            n = (-n[0], -n[1])
        def at(t, d):
            return (p[0] + u[0] * t + n[0] * d, p[1] + u[1] * t + n[1] * d)
        def box(a, b, d0, d1):
            return self.ring([at(a, d0), at(b, d0), at(b, d1), at(a, d1)])
        box.at, box.long = at, size
        return box

    def circle(self, a, o, radius, n=36):
        return self.ring([(a + radius * math.cos(2 * math.pi * i / n), o + radius * math.sin(2 * math.pi * i / n)) for i in range(n)])

    def arc(self, a, o, r_in, r_out, deg0, deg1, n=24):
        """A piece of a ring between two radii, from deg0 to deg1 (0 = along, 90 = out)."""
        t = [math.radians(deg0 + (deg1 - deg0) * i / n) for i in range(n + 1)]
        outer = [(a + r_out * math.cos(x), o + r_out * math.sin(x)) for x in t]
        inner = [(a + r_in * math.cos(x), o + r_in * math.sin(x)) for x in reversed(t)]
        return self.ring(outer + inner)


def part(ring, base, top, roof=0, shape=''):
    return [[ring], base, top, roof, shape, None, 0]


def drawn_from():
    return json.load(open(PINS, encoding='utf-8')) if PINS.exists() else {}


def keep_pins(ids, records):
    """Keep the pin of each drawing not kept yet. Run it before a record's pin is moved."""
    pins = drawn_from()
    for i in ids:
        pins.setdefault(i, [records[i]['lat'], records[i]['lon']])
    lines = ',\n'.join(json.dumps(i, ensure_ascii=False) + ': ' + json.dumps(pins[i]) for i in sorted(pins))
    PINS.write_text('{\n' + lines + '\n}\n', encoding='utf-8')


class Hand:
    def __init__(self, rec):
        self.id = rec['id']
        # The pin the drawing was measured from, which stays put when the record's own pin is moved.
        self.pin = tuple(drawn_from().get(rec['id']) or (rec['lat'], rec['lon']))
        f = HAND / 'mapped' / (rec['id'] + '.json')
        self.mapped = json.load(open(f, encoding='utf-8')) if f.exists() else None
        self.part = part

    def site(self, bearing, lat=None, lon=None):
        return Site(self.pin[0] if lat is None else lat, self.pin[1] if lon is None else lon, bearing)

    def load(self, name):
        return json.load(open(HAND / 'mapped' / name, encoding='utf-8'))


def build(rec):
    return runpy.run_path(str(HAND / (rec['id'] + '.py')))['draw'](Hand(rec))


def check(rec, m):
    """What is wrong with a model, as a list of sentences; empty when it can be published."""
    bad = []
    lat, lon = rec['lat'], rec['lon']
    k = math.cos(math.radians(lat)) * 111320
    def far(p):
        return math.hypot((p[0] - lon) * k, (p[1] - lat) * 111320)
    if not m.get('o') or not m.get('p'):
        return ['no outline or no parts']
    for ring in m['o']:
        if len(ring) < 4 or ring[0] != ring[-1]:
            bad.append('an outline ring is not closed or has under 3 corners')
    for i, q in enumerate(m['p']):
        if len(q) != 7:
            bad.append(f'part {i}: not [rings, base, top, roof, shape, direction, across]'); continue
        rings, base, top, roof, shape = q[0], q[1], q[2], q[3], q[4]
        if not (top > base >= 0):
            bad.append(f'part {i}: top {top} is not above base {base}')
        if roof < 0 or roof > top - base + 1e-6:
            bad.append(f'part {i}: roof {roof} does not fit between base {base} and top {top}')
        if shape not in SHAPES:
            bad.append(f'part {i}: roof shape {shape!r} is not one the page draws')
        if top > 450:
            bad.append(f'part {i}: {top} m high')
        for ring in rings:
            if len(ring) < 4 or ring[0] != ring[-1]:
                bad.append(f'part {i}: a ring is not closed or has under 3 corners')
            if any(far(p) > 1500 for p in ring):
                bad.append(f'part {i}: a corner is over 1500 m from the pin')
    g = m.get('g')
    if g is not None and (not isinstance(g, list) or not g or len(g) > 11 or any(not isinstance(r, str) or len(r) > 11 or set(r) - set('#.') for r in g)):
        bad.append("the mark is not rows of '#' and '.', at most 11 by 11")
    if 'v' in m and not (isinstance(m['v'], (int, float)) and 0 <= m['v'] < 360):
        bad.append('v is not a bearing from 0 to 360')
    return bad


def picture(rec, m, path):
    """The model as the page will stand it, seen from the side it opens on and from behind, and from above."""
    from PIL import Image, ImageDraw
    lat, lon = rec['lat'], rec['lon']
    k = math.cos(math.radians(lat)) * 111320
    prisms = []   # (ring in metres east/north, base, top)
    for q in m['p']:
        ring = [((p[0] - lon) * k, (p[1] - lat) * 111320) for p in q[0][0][:-1]]
        base, top, roof, shape = q[1], q[2], q[3], q[4]
        if roof > 0 and shape and shape not in ('flat', 'skillion'):
            eave, n = top - roof, 6
            cx, cy = sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)
            if eave > base:
                prisms.append((ring, base, eave))
            for i in range(n):
                c = (i + 1) / n
                f = math.sqrt(max(0, 1 - c * c)) if shape in ('dome', 'round', 'onion') else 1 - (0.35 * c if shape == 'mansard' else c * 0.92)
                prisms.append(([(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in ring], eave + roof * i / n, eave + roof * c))
        else:
            prisms.append((ring, base, top))
    W, H = 760, 560
    img = Image.new('RGB', (W * 2, H * 2), 'white')
    d = ImageDraw.Draw(img)
    views = [(m.get("v", 0), 24, 'as it opens (looking along v)'), ((m.get("v", 0) + 180) % 360, 24, 'from behind'),
             ((m.get("v", 0) + 90) % 360, 24, 'from its left side'), (m.get('v', 0), 89, 'from above')]
    for n, (bearing, elev, label) in enumerate(views):
        ox, oy = (n % 2) * W, (n // 2) * H
        b, e = math.radians(bearing), math.radians(elev)
        def proj(x, y, z):
            # right = square to the bearing; depth = along it
            r = x * math.cos(b) - y * math.sin(b)
            f = x * math.sin(b) + y * math.cos(b)
            return (r, f * math.sin(e) + z * math.cos(e), f)
        pts = [proj(x, y, z) for ring, lo, hi in prisms for x, y in ring for z in (lo, hi)]
        x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
        y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
        s = min((W - 40) / max(x1 - x0, 1), (H - 60) / max(y1 - y0, 1))
        def px(p):
            return (ox + 20 + (p[0] - x0) * s, oy + H - 20 - (p[1] - y0) * s)
        faces = []
        for ring, lo, hi in prisms:
            nn = len(ring)
            for i in range(nn):
                a, c = ring[i], ring[(i + 1) % nn]
                quad = [proj(a[0], a[1], lo), proj(c[0], c[1], lo), proj(c[0], c[1], hi), proj(a[0], a[1], hi)]
                faces.append((sum(p[2] for p in quad) / 4 - hi * 0.001, [px(p) for p in quad], (238, 238, 238)))
            roofp = [proj(x, y, hi) for x, y in ring]
            faces.append((sum(p[2] for p in roofp) / nn - hi * math.tan(e) * 0.9 - 0.01, [px(p) for p in roofp], (255, 255, 255)))
        for _, poly, fill in sorted(faces, key=lambda f: -f[0]):
            d.polygon(poly, fill=fill, outline=(60, 60, 60))
        d.text((ox + 8, oy + 6), f'{label}; bearing {bearing:.0f}', fill=(160, 0, 120))
    img.save(path)


def main():
    records = {r['id']: r for r in json.load(open(ROOT / 'institutions.json', encoding='utf-8')) if r.get('id')}
    ids = sorted(f.stem for f in HAND.glob('*.py'))
    if '--check' in sys.argv:
        i = sys.argv.index('--check')
        rid = sys.argv[i + 1]
        rec = records[rid]
        m = build(rec)
        bad = check(rec, m)
        tops = [q[2] for q in m['p']]
        print(f"{rid}: {len(m['p'])} parts, tallest {max(tops)} m, opens looking along {m.get('v')}")
        for row in m.get('g') or ['(no mark)']:
            print('   ' + row)
        kept = drawn_from().get(rid)
        if kept and kept != [rec['lat'], rec['lon']]:
            print(f'measured from {kept[0]}, {kept[1]}, not from the record\'s present pin')
        for b in bad:
            print('WRONG: ' + b)
        if len(sys.argv) > i + 2:
            picture(rec, m, sys.argv[i + 2])
            print('picture: ' + sys.argv[i + 2])
        sys.exit(1 if bad else 0)
    # --keep-pins ID,ID: before pins are moved, keep the ones these drawings were measured from
    if '--keep-pins' in sys.argv:
        keep_pins(sys.argv[sys.argv.index('--keep-pins') + 1].split(','), records)
        return
    # --skip ID,ID: leave these out (a file still being written)
    if '--skip' in sys.argv:
        skip = set(sys.argv[sys.argv.index('--skip') + 1].split(','))
        ids = [i for i in ids if i not in skip]
    DEST.mkdir(exist_ok=True)
    index = DEST / 'index.json'
    have = set(json.load(open(index, encoding='utf-8'))) if index.exists() else set()
    done = []
    for rid in ids:
        assert rid in records, f'{rid} is not a record'
        m = build(records[rid])
        bad = check(records[rid], m)
        assert not bad, f'{rid}: ' + '; '.join(bad)
        json.dump(m, open(DEST / (rid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        have.add(rid)
        done.append(rid)
    json.dump(sorted(have), open(index, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(sorted(done), open(DEST / 'by_hand.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    keep_pins(done, records)
    print(f'{len(done)} drawn by hand')


if __name__ == '__main__':
    main()
