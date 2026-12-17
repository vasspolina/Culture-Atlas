#!/usr/bin/env python3
"""Buildings drawn by hand, for the building view, where OpenStreetMap's own mapping is too plain to draw from.

tools/building_models.py takes each space's building as OpenStreetMap maps it. A few landmark buildings are mapped there
as one flat block (the Guggenheim in New York: no rotunda), and the building view then shows a box. Such a building is
described here instead, in metres, from photographs and published dimensions, and written in the same form as the mapped
ones (plus `v`, the bearing the camera looks along when the building opens, and `g`, the building's mark on the map as rows of cells): assets/buildings/<record id>.json, with the id added to assets/buildings/index.json and to
assets/buildings/by_hand.json, the list building_models.py reads so that it neither overwrites nor removes these files.

Usage: python3 tools/buildings_by_hand.py
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / 'assets' / 'buildings'


class Site:
    """A local frame in metres: `along` runs with the street the building faces, `out` runs square to it, to its right."""

    def __init__(self, lat, lon, bearing):
        self.lat, self.lon = lat, lon
        b = math.radians(bearing)
        self.u = (math.sin(b), math.cos(b))     # along, as (east, north)
        self.v = (math.cos(b), -math.sin(b))    # out
        self.k = math.cos(math.radians(lat)) * 111320

    def at(self, along, out):
        e, n = along * self.u[0] + out * self.v[0], along * self.u[1] + out * self.v[1]
        return [round(self.lon + e / self.k, 6), round(self.lat + n / 111320, 6)]

    def ring(self, pts):
        r = [self.at(a, o) for a, o in pts]
        return r + [r[0]]

    def box(self, a0, a1, o0, o1):
        return self.ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def circle(self, a, o, radius, n=36):
        return self.ring([(a + radius * math.cos(2 * math.pi * i / n), o + radius * math.sin(2 * math.pi * i / n)) for i in range(n)])


def part(ring, base, top, roof=0, shape=''):
    return [[ring], base, top, roof, shape, None, 0]


def guggenheim():
    """Solomon R. Guggenheim Museum, 1071 Fifth Avenue (Frank Lloyd Wright, 1959; annex Gwathmey Siegel, 1992).

    From the view from Fifth Avenue and 88th Street (Wikimedia Commons, "Solomon R. Guggenheim Museum (48059131351).jpg"),
    views across the Central Park reservoir, and the dimensions in the building's Wikipedia article: a bowl-shaped main
    gallery to the south, a four-storey monitor to the north and a ten-storey annex to the northeast; the skylight at about
    29 m; the annex 9.8 m deep and 41 m tall. The rotunda's place and its top width (39 m) are the circle that the curved
    side of OpenStreetMap's footprint fits. `along` runs up Fifth Avenue from 88th Street to 89th; `out` runs away from the
    avenue; the frontage is at out = -12.8, the lot from along = -28.5 to 33.
    """
    s = Site(40.782993, -73.958925, 28.5)
    ra, ro = -9.0, 2.5            # the rotunda's middle
    p = []
    # The ground: the glazed drum under the rotunda, set back, and the low wing that runs north to the monitor.
    p.append(part(s.circle(ra, ro, 13.0), 0, 4.6))
    p.append(part(s.box(-4, 33, -10.5, 7.4), 0, 4.6))
    # The long band at the first floor: a wide ring round the rotunda that runs on up the avenue as a bridge to the monitor.
    p.append(part(s.circle(ra, ro, 17.6), 4.6, 9.4))
    p.append(part(s.box(-9, 26, -12.8, -2), 4.6, 9.4))
    # The bowl: four bands, each wider than the one below, with a shadowed gap under each.
    z = 9.4
    for radius, height in ((16.3, 3.6), (17.4, 3.6), (18.5, 3.6), (19.5, 4.2)):
        p.append(part(s.circle(ra, ro, radius - 1.6), z, z + 0.8))
        p.append(part(s.circle(ra, ro, radius), z + 0.8, z + 0.8 + height))
        z += 0.8 + height
    # The roof: a low drum and the skylight's dome, to 29 m.
    p.append(part(s.circle(ra, ro, 9.4), z, 29.0, 29.0 - z - 0.6, 'dome'))
    # Behind the bowl on 88th Street: the service block and the stair tower that stands beside the bands.
    p.append(part(s.box(-28.5, 2.5, 15.5, 21.7), 0, 13.0))
    p.append(part(s.box(-28.5, -17.5, 16.5, 21.7), 13.0, 21.0))
    # The monitor: a small drum with one projecting ring, on the corner of 89th Street.
    ma, mo = 24.0, -4.0
    p.append(part(s.circle(ma, mo, 7.6, 24), 9.4, 11.4))
    p.append(part(s.circle(ma, mo, 8.8, 24), 11.4, 13.4))
    p.append(part(s.circle(ma, mo, 7.6, 24), 13.4, 16.6))
    # The annex: a thin slab behind the monitor, its broad face to the avenue.
    p.append(part(s.box(4, 33, 7.4, 17.2), 0, 41.0))
    # The ground the building stands on, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(21.4, 26.0), (30.9, 20.6), (23.7, 7.5), (16.2, -5.9), (20.5, -8.2), (19.0, -10.9), (11.1, -25.2), (5.4, -35.4),
               (2.8, -32.8), (1.6, -33.0), (-12.3, -25.2), (-15.7, -22.5), (-18.4, -19.1), (-22.2, -16.4), (-23.6, -13.9),
               (-24.1, -11.1), (-23.3, -7.6), (-21.6, -6.5), (-20.5, -2.0), (-19.0, 1.0), (-16.2, 4.7), (-12.6, 7.5),
               (-9.6, 9.1), (-2.9, 21.6), (4.5, 35.1)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Seen from Fifth Avenue, as in the photographs: the camera looks east across the avenue at the bowl.
    # Its mark on the map: the same view as a few cells, the annex behind the bowl's widening bands.
    mark = ['##.........',
            '##.########',
            '##.........',
            '##..######.',
            '##.........',
            '##...####..',
            '##.........',
            '###########',
            '#####.#####']
    return {'o': [o + [o[0]]], 'p': p, 'v': 80, 'g': mark}


BY_HAND = {'solomon-r-guggenheim-museum': guggenheim}

DEST.mkdir(exist_ok=True)
records = {r['id'] for r in json.load(open(ROOT / 'institutions.json', encoding='utf-8')) if r.get('id')}
index = DEST / 'index.json'
have = set(json.load(open(index, encoding='utf-8'))) if index.exists() else set()
for rid, draw in BY_HAND.items():
    assert rid in records, f'{rid} is not a record'
    json.dump(draw(), open(DEST / (rid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    have.add(rid)
json.dump(sorted(have), open(index, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(sorted(BY_HAND), open(DEST / 'by_hand.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f'{len(BY_HAND)} drawn by hand: {", ".join(sorted(BY_HAND))}')
