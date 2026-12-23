"""MOCA Cleveland, Museum of Contemporary Art Cleveland, 11400 Euclid Avenue at Mayfield Road, Uptown, Cleveland.
Farshid Moussavi (Farshid Moussavi Architecture, design from FOA), with Westlake Reed Leskosky; built 2010-2012.

One faceted volume clad in mirror-finish black stainless steel. It rises from a six-sided base to a four-sided top,
so its sides are eight planes, triangles and trapezoids. Published: four storeys, about 34,000 sq ft, 60 ft
(18.3 m) high in most sources, 67 1/2 ft in the museum's Google Arts & Culture story (taken here: 20.5 m to the
parapet); a 92 ft (28 m) square core and top (Bluffton University page). The base is OpenStreetMap way 190818686
(name tag "Museum of Contemporary Art Cleveland", wikidata Q6940816), about 37 m across; its six main corners are
used as the hexagon. The square top's direction (sides at bearings 75 and 165) is read from Esri World Imagery seen
from above. Estimated: that the square is centred on the base, and its exact size (28 m).

The faces are ruled from base to top: the two hexagon sides that run square to `along` pair with two top edges
(trapezoids); the hexagon's two far points, north and south, pair with the other two top edges (triangles that lean
in); the remaining four base sides each rise to one top corner. Stacked slices draw this.
`along` runs at bearing 75 (east-north-east, with the square top's sides), `out` at 165 (south, toward Euclid).
The record's pin (41.508, -81.605) is on the parking garage about 100 m south; the building stands at 41.50894, -81.60475.
"""
import math

LAT, LON = 41.50894, -81.60475


def draw(h):
    s = h.site(75, LAT, LON)
    m = s.k   # metres per degree of longitude here

    def en(e, n):
        return s.of([LON + e / m, LAT + n / 111320])

    # hexagon corners (east, north metres from the centre), from the mapped way
    A, B, C, D, E, F = (en(*p) for p in [(-19.4, 6.0), (-12.0, -16.5), (4.5, -18.7), (17.0, -8.0), (12.0, 13.5), (-6.7, 17.8)])
    hw = 14.0
    T = [(-hw, -hw), (-hw, hw), (hw, hw), (hw, -hw)]
    base = [A, B, C, D, E, F]
    # walk the hexagon; each base corner pairs with one or two top corners so that faces are planar
    # order of the hexagon in the frame by angle
    order = sorted(range(6), key=lambda i: math.atan2(base[i][1], base[i][0]))
    hexo = [base[i] for i in order]
    topo = sorted(T, key=lambda t: math.atan2(t[1], t[0]))
    # merge the two cyclic sequences by angle: a ruled loft between the hexagon and the square
    ev = [(math.atan2(p[1], p[0]), 'b', p) for p in hexo] + [(math.atan2(t[1], t[0]), 't', t) for t in topo]
    ev.sort()
    pairs = []
    lastb = hexo[-1]
    lastt = topo[-1]
    for _, kind, p in ev:
        if kind == 'b':
            lastb = p
        else:
            lastt = p
        pairs.append((lastb, lastt))

    top, n = 20.5, 10
    parts = []
    for i in range(n):
        f = (i + 0.5) / n
        ring = [(b[0] + (t[0] - b[0]) * f, b[1] + (t[1] - b[1]) * f) for b, t in pairs]
        parts.append(h.part(s.ring(ring), round(top * i / n, 2), round(top * (i + 1) / n, 2), 0, 'flat'))
    outline = [s.ring(hexo)]
    return {
        'o': outline,
        'p': parts,
        'v': 30,
        'g': [
            '###########',
            '###########',
            '.#########.',
            '.#########.',
            '..#######..',
            '..#######..',
            '..#######..',
            '...#####...',
        ],
    }
