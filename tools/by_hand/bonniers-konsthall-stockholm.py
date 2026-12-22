"""Bonniers Konsthall, Torsgatan 19, Stockholm (Johan Celsing Arkitektkontor, opened September 2006; refurbished by
Marge Arkitekter, reopened 2016).

A glass wedge on a triangular plan with rounded corners, wedged between the curve of Torsgatan (north-east) and the
railway cutting by Klarastrandsleden (south), at the foot of the much larger Bonnierhuset (Ivar Tengbom, 1949, with
its 18-storey tower), which it touches at its west end. The building is the konsthall's own, purpose-built for it;
since 2023 the Swedish Holocaust Museum (Sveriges museum om Förintelsen) rents a floor in it. Bonnierhuset is not
drawn here: only the konsthall's wedge (OpenStreetMap way 35205940, tagged Bonniers konsthall, five levels, flat).

Sources: OpenStreetMap (the outline, five levels, flat roof, the main entrance node on Torsgatan); Swedish Wikipedia
(five storeys, triangular plan with rounded corners following Torsgatan); Wikimedia Commons photographs
"Bonniers konsthall.JPG" (the Torsgatan front, from the east), "Bonnier Art Gallery.jpg" (the south front from across
the railway), "Bonniers konsthall - 20230930 - 05.jpg" (along Torsgatan from the west) and "Statens musiksamlingar ...
Torsgatan 19.JPG" (the entrance front). They show a ground floor of glass over a low brick plinth on the whole plan,
and on the eastern two thirds a slab of four more storeys: a taller second storey under a white band, then three
glazed office-height storeys, flush to a flat roof with a thin parapet; the slab's ends are rounded, the sharp east
tip as a full half-round. West of the slab the ground floor goes on, one storey high, to Bonnierhuset.

Published: five storeys, the plan (OpenStreetMap outline, kept as mapped). Estimated from the photographs: ground
floor 5.0 m, second storey 4.4 m, upper storeys 3.7 m each, top 20.5 m with the parapet; the slab's west end at
about two thirds of the south front's length from the tip (measured on the near-frontal photograph from the south).

`along` runs east, `out` runs south, from a point near the middle of the wedge (59.337, 18.0429); the south front
runs from along -57.8 to the tip at along 26.5, Torsgatan is on the north-east side (negative out). The pin stands on
the main entrance in the Torsgatan front.
"""

import math

LAT, LON = 59.337, 18.0429
SLAB_WEST = -30.0     # along, where the four upper storeys end
LEVELS = [(0.0, 5.0), (5.0, 9.4), (9.4, 13.1), (13.1, 16.8), (16.8, 20.5)]


def clip_east(pts, x0):
    """The part of a polygon (along, out) east of along = x0."""
    out = []
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        ina, inb = a[0] >= x0, b[0] >= x0
        if ina:
            out.append(a)
        if ina != inb:
            t = (x0 - a[0]) / (b[0] - a[0])
            out.append((x0, a[1] + t * (b[1] - a[1])))
    return out


def round_west(pts, x0, r=4.0, n=5):
    """Round the two corners made by the cut at along = x0 with radius r."""
    res = []
    m = len(pts)
    for i, p in enumerate(pts):
        if abs(p[0] - x0) > 1e-6:
            res.append(p)
            continue
        prev, nxt = pts[i - 1], pts[(i + 1) % m]
        def unit(q):
            d = math.hypot(q[0] - p[0], q[1] - p[1])
            return ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        u0, u1 = unit(prev), unit(nxt)
        a = (p[0] + u0[0] * r, p[1] + u0[1] * r)
        c = (p[0] + u1[0] * r, p[1] + u1[1] * r)
        for k in range(n + 1):     # quadratic curve from a to c with p as control point
            t = k / n
            res.append(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * p[0] + t * t * c[0],
                        (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * p[1] + t * t * c[1]))
    return res


def draw(h):
    s = h.site(90, LAT, LON)
    m = h.mapped
    if m and m.get('o'):
        ring = m['o'][0]
    else:
        ring = [[18.0433002, 59.3368547], [18.0418824, 59.3370458], [18.0420003, 59.3372776],
                [18.0420249, 59.3373274], [18.0425517, 59.3371302], [18.0428204, 59.3370417],
                [18.0433337, 59.3369135], [18.0433584, 59.3368991], [18.0433672, 59.3368838],
                [18.0433594, 59.3368698], [18.0433504, 59.3368617], [18.0433289, 59.3368555],
                [18.0433002, 59.3368547]]
    plan = [s.of(p) for p in ring[:-1]]
    outline = s.ring(plan)
    slab = s.ring(round_west(clip_east(plan, SLAB_WEST), SLAB_WEST))
    p = [h.part(outline, *LEVELS[0])]
    for base, top in LEVELS[1:-1]:
        p.append(h.part(slab, base, top))
    p.append(h.part(slab, LEVELS[-1][0], LEVELS[-1][1], 0, 'flat'))
    return {
        'o': [outline],
        'p': p,
        'v': 215,
        'g': [
            '...........',
            '.########..',
            '#########..',
            '#########..',
            '#########..',
            '###########',
            '###########',
            '...........',
        ],
    }
