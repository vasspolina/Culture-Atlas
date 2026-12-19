"""Oman Across Ages Museum, Manah, Ad Dakhiliyah (COX Architecture, foundation stone 2015, opened 13 March 2023).

OpenStreetMap maps the museum as a single point at the pin and has no outline for it. The building stands on a
triangular walled site east of the Nizwa road, and Esri World Imagery shows it complete with its gardens. Its plan is a
long triangle pointing north. The roof planes were traced from that imagery (zoom 18, about 0.55 m a pixel).
The massing was read from the aerial photographs on ArchDaily (Phil Handforth: "01_OAAM", taken from the south, and
"18_OAAM", taken from the west-south-west) and from Designboom's view of the north blade from the lawn. The parts are:
- the blade: a great inclined roof plane that rises northwards to a sharp tip at the north point, clad in stone,
  with copper underneath;
- the long gallery wing along the west side, stepping down in terraces towards the gardens;
- a raised glass box where the wing meets the entrance;
- the wedge: a sloping triangular roof south-west of the box, whose prow overhangs a pool;
- the flat canopy of the welcome forecourt on slender columns;
- the long east roof, which falls from the middle of the building to the ground at the south-east point.

Published: the 300,000 m2 site, about 66,591 m2 of building on it (The National), and 38,600 m2 of floor
area. No height is published. Estimated from the photographs, by comparing each part with the gallery wing: the wing
at 9, 13.5 and 18 m in three terraces, the glass box 19 m, the canopy 11 to 12.5 m, and the wedge falling from 18 m
to 9 m at its prow, raised 4 m over the pool. The blade rises from 18 m to 32 m at the tip. That is about 1.7 to 1.9
times the wing in both aerial views. The shadow in the imagery suggests a little less, the low view from the lawn
more. The east roof falls from 18 m to about 1 m.

Positions are pixels of the zoom-18 Esri tiles: x from tile column 172981 and y from tile row 114026, both times 256.
They are converted here to longitude and latitude. The plan runs about 570 m north to south and 280 m east to west
at its southern side. The pin stands on the building, by the canopy and the wedge.
"""
import math

X0, Y0, Z = 172981 * 256, 114026 * 256, 256 * 2 ** 18


def ll(p):
    x, y = X0 + p[0], Y0 + p[1]
    lon = x / Z * 360 - 180
    lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / Z))))
    return [round(lon, 6), round(lat, 6)]


def ring(pts):
    r = [ll(p) for p in pts]
    return r + [r[0]]


def clip(poly, f):
    """The part of a polygon where f(x, y) <= 0 (f linear)."""
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        fa, fb = f(*a), f(*b)
        if fa <= 0:
            out.append(a)
        if (fa < 0 < fb) or (fb < 0 < fa):
            t = fa / (fa - fb)
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return out


def band(poly, f, lo, hi):
    """The part of a polygon where lo <= f <= hi."""
    return clip(clip(poly, lambda x, y: lo - f(x, y)), lambda x, y: f(x, y) - hi)


def draw(h):
    part = h.part
    p = []

    def add(poly, base, top):
        if len(poly) >= 3:
            p.append(part(ring(poly), base, round(top, 1)))

    # The outline of the whole roof, as the imagery shows it, clockwise from the north point.
    A, B, C, D, E = (918, 478), (1015, 820), (1060, 960), (1108, 1290), (985, 1510)
    F, G, H, I, J, K, L, M = (905, 1300), (880, 1372), (790, 1410), (600, 1410), (710, 1160), (790, 960), (808, 700), (848, 640)
    outline = [A, B, C, D, E, F, G, H, I, J, K, L, M]

    # The blade: the inclined plane that rises north to the tip, in slices across it.
    blade = [A, B, (1040, 900), (860, 900), (860, 660), M]
    cuts = [900, 820, 750, 690, 630, 580, 530, 478]
    for y1, y0 in zip(cuts, cuts[1:]):
        top = 18 + (900 - y0) / (900 - 478) * 14
        add(band(blade, lambda x, y: y, y0, y1), 0, top)

    # The middle, between the blade, the wing and the east roof.
    add([(860, 900), (1040, 900), C, (1066, 1000), (850, 1000)], 0, 18)

    # The gallery wing along the west side, in three terraces stepping down to the gardens.
    wing = [L, M, (860, 660), (860, 1000), (850, 1060), (800, 1160), J, K]
    west = [J, K, L]
    add(wing, 0, 9)
    for dx, top in ((22, 13.5), (44, 18)):
        # keep what lies east of the west edge moved dx pixels east, cut along its two straight pieces
        poly = wing
        (x1, y1), (x2, y2), (x3, y3) = [(q[0] + dx, q[1]) for q in west]
        lower = clip(poly, lambda x, y: (y2 - y1) * (x - x1) - (x2 - x1) * (y - y1))
        lower = clip(lower, lambda x, y: y2 - y)
        upper = clip(poly, lambda x, y: (y3 - y2) * (x - x2) - (x3 - x2) * (y - y2))
        upper = clip(upper, lambda x, y: y - y2)
        add(lower, 9 if top == 13.5 else 13.5, top)
        add(upper, 9 if top == 13.5 else 13.5, top)

    # The glass box at the junction of the wing and the entrance.
    add([(800, 1160), (850, 1060), (880, 1190), (790, 1190)], 0, 19)

    # The wedge: falling from its high corner by the box to the prow at the south-west, the prow raised over the pool.
    wedge = [I, J, (800, 1160), (790, 1190), (790, 1410)]
    ax, ay, dx, dy = 800, 1160, -200, 250

    def t(x, y):
        return ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)
    steps = [0, 0.2, 0.4, 0.55, 0.7, 0.85, 1.01]
    for t0, t1 in zip(steps, steps[1:]):
        top = 18 - 9 * t1
        add(band(wedge, t, t0, t1), 4 if t0 >= 0.7 else 0, top)

    # The welcome canopy: a flat roof on columns over the forecourt.
    add([(790, 1190), (880, 1190), (905, 1300), (880, 1372), (790, 1372)], 11, 12.5)
    for cx, cy in ((815, 1220), (855, 1220), (815, 1280), (865, 1280), (815, 1340), (860, 1340)):
        add([(cx - 1, cy - 1), (cx + 1, cy - 1), (cx + 1, cy + 1), (cx - 1, cy + 1)], 0, 11)

    # The east roof, falling south-east to the ground, in slices.
    east = [(850, 1000), (1066, 1000), D, E, F, (850, 1060)]
    cuts = [1000, 1080, 1160, 1240, 1320, 1400, 1460, 1510]
    for y0, y1 in zip(cuts, cuts[1:]):
        add(band(east, lambda x, y: y, y0, y1), 0, max(1.0, 18 * (1510 - (y0 + y1) / 2) / 510))

    # Its mark: the blade rising from the ground to its tip, the low gallery box beside it.
    mark = ['......#....',
            '.....##....',
            '....###....',
            '...####....',
            '..#####....',
            '.######.###',
            '#######.###',
            '###########']
    # Seen from the south-south-west, as in the aerial photographs: the wedge and the wing in front, the blade behind.
    return {'o': [ring(outline)], 'p': p, 'v': 25, 'g': mark}
