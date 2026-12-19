"""Astrup Fearnley Museet, Strandpromenaden 2, Tjuvholmen, Oslo (Renzo Piano Building Workshop with Narud Stokke
Wiig, opened 29 September 2012).

Three wood-clad blocks under one glass roof that leaps a canal: on Skjæret, the outer tip of Tjuvholmen, the building
for changing exhibitions, whose roof falls toward the sculpture park until it almost touches the ground at the east
tip; north of the canal, the collection building and the office block, under the higher half of the same roof, which
rises toward Tjuvholmen allé and the north-east. The roof is drawn as one sail, cut into strips, each a one-way
(skillion) plane laid at the slope the sail has there, as a thin plate over solid blocks that stop just under it.
Sources: OpenStreetMap (building relations 12370134, 12373875 and way 156850508, and the three glass roofs mapped as
building=roof, ways 1039892620, 1039892347 and 1039892591), whose outlines agree with Esri World Imagery; the
Fondazione Renzo Piano project page (height 25 m, five floors over two basements); the RPBW project page (the roof
almost touches the ground on the Skjæret side); Wikimedia Commons photographs: "Astrup Fearnley Museet seen from the
fjord.jpg" and "Astrup Fearnley Museet og skulpturparken sett fra sjøen.jpg" (the south-east side from the water),
"Astrup Fearnley Museet, Oslo 2024.jpg" (the Skjæret building's north-east gable from the bridge),
"Astrup Fearnley Museum of Modern Art.jpg" (the canal and the roof beams across it), "... entrance Skjæret.JPG".
Published: the 25 m top. Estimated from the photographs, scaled by the 76 m south-east side of the Skjæret building:
the sail's edge along the canal rising from about 13 m to 18.5 m, its south-east edge falling from 9 m to 1 m at the
east tip, the north side of the roof rising from 10 m at the south-west end of the complex to 25 m at the north-east.
Frame: `along` runs north-east up the canal (bearing 45) from the pin; `out` runs square to it, toward the
south-east, so the canal-side edge of the Skjæret roof lies at out = -11 and the blocks north of the canal at
out = -20 to -64. The pin stands on the Skjæret building.
"""
import math

BEARING = 45.0

# OpenStreetMap's outlines, in metres (along, out) from the pin.
SKJAERET = [(-50.2, 2.3), (-53.9, -5.8), (-45.6, -5.8), (25.5, -5.9), (24.4, 2.1), (20.4, 2.1), (17.7, 22.5), (-16.8, 12.3)]
SKJAERET_ROOF = [(-18.2, -11.1), (-27.4, -11.2), (-40.8, -10.9), (-46.8, -10.9), (-62.2, -10.6), (-55.8, 3.4),
                 (18.7, 26.0), (31.1, -11.7)]
NORTH = [(-19.9, -25.8), (-18.0, -48.6), (22.3, -59.5), (25.2, -49.0), (23.7, -48.6), (25.3, -42.9), (27.1, -36.7),
         (28.6, -36.7), (27.4, -26.2)]
NORTH_ROOF = [(11.6, -21.0), (36.1, -21.2), (22.6, -64.3), (-23.4, -51.5), (-27.4, -11.2), (-18.2, -11.1), (-17.3, -20.6)]
WEST = [(-98.6, -31.6), (-56.7, -43.0), (-48.8, -26.0), (-56.0, -26.2), (-54.8, -23.2), (-94.3, -23.1)]
WEST_ROOF = [(-46.8, -10.9), (-40.8, -10.9), (-46.7, -23.6), (-43.0, -23.6), (-54.0, -47.3), (-105.0, -33.1),
             (-98.9, -19.5), (-51.1, -20.1)]
# The glass over the piazza and the bridge between the two northern blocks.
PIAZZA_ROOF = [(-41.5, -11.0), (-27.4, -11.2), (-23.4, -45.0), (-44.0, -45.0)]


def lin(x, pts):
    """Piecewise-linear through (x, y) points, held level beyond the ends."""
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def ridge(a):
    # The sail's edge along the canal (out = -11): about 13 m at the south-west end, 18.5 m over the north-east gable.
    return lin(a, [(-105, 10.4), (-62.2, 13.0), (31.1, 18.5)])


def sail(a, o):
    """The roof's height at (along, out)."""
    if o >= -11:
        # Skjæret: down from the canal edge to the south-east edge, which falls from 9 m to 1 m at the east tip.
        o_se = 3.4 + (a + 55.8) * 22.6 / 74.5
        se = lin(a, [(-56, 9.0), (-26, 7.5), (0, 4.5), (18.7, 1.0)])
        t = max(0.0, min(1.0, (o + 11) / max(1.0, o_se + 11)))
        return ridge(a) + (se - ridge(a)) * t
    # North of the canal: up from the canal edge to the north side, 10 m at the south-west end, 25 m at the north-east.
    north = lin(a, [(-105, 10.0), (22.6, 25.0)])
    t = max(0.0, min(1.0, (-11 - o) / 53.0))
    return ridge(a) + (north - ridge(a)) * t


def clip(poly, keep):
    """The part of a polygon where keep(p) >= 0 (keep is linear)."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        kp, kq = keep(p), keep(q)
        if kp >= 0:
            out.append(p)
        if (kp >= 0) != (kq >= 0):
            t = kp / (kp - kq)
            out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out


def strips(poly, step):
    lo, hi = min(p[0] for p in poly), max(p[0] for p in poly)
    n = max(1, round((hi - lo) / step))
    for i in range(n):
        a0, a1 = lo + (hi - lo) * i / n, lo + (hi - lo) * (i + 1) / n
        r = clip(clip(poly, lambda q: q[0] - a0), lambda q: a1 - q[0])
        if len(r) >= 3:
            yield r


def slope(r):
    """The bearing a plane laid on the sail over ring r falls toward."""
    ca, co = sum(p[0] for p in r) / len(r), sum(p[1] for p in r) / len(r)
    ga = (sail(ca + 1, co) - sail(ca - 1, co)) / 2
    go = (sail(ca, co + 1) - sail(ca, co - 1)) / 2
    b = math.radians(BEARING)
    # along = (sin b, cos b) east/north; out = (cos b, -sin b)
    e = ga * math.sin(b) + go * math.cos(b)
    n = ga * math.cos(b) - go * math.sin(b)
    return round(math.degrees(math.atan2(-e, -n)) % 360)


def draw(h):
    s = h.site(BEARING)
    p = []

    def block(r, below):
        zs = [sail(a, o) for a, o in r]
        top, low = max(zs) - below, min(zs) - below
        if top < 1.0:
            return
        low = max(low, 0.6)
        p.append([[s.ring(r)], 0, round(top, 2), round(top - low, 2), 'skillion', slope(r), 0])

    def plate(r):
        zs = [sail(a, o) for a, o in r]
        top, low = max(zs), min(zs)
        base = max(0.0, low - 0.9)
        p.append([[s.ring(r)], round(base, 2), round(top, 2), round(top - low, 2), 'skillion', slope(r), 0])

    # The three blocks, solid up to just under the roof.
    for walls, step in ((SKJAERET, 10.0), (NORTH, 10.0), (WEST, 10.0)):
        for r in strips(walls, step):
            block(r, 0.7)
    # The roof: one glass sail over all three and over the piazza, a thin plate cut into strips.
    for roof, step in ((SKJAERET_ROOF, 10.5), (NORTH_ROOF, 10.5), (WEST_ROOF, 10.5), (PIAZZA_ROOF, 15.0)):
        for r in strips(roof, step):
            plate(r)
    o = [s.ring(SKJAERET), s.ring(NORTH), s.ring(WEST)]
    # Its mark: the Skjæret building from the fjord, the glass sail rising to its prow over the wooden walls.
    mark = ['.........##',
            '.......####',
            '.....######',
            '...#######.',
            '.########..',
            '#########..',
            '###########']
    # Seen from the fjord, as in the photographs: the camera looks north-north-west at the south-east side.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
