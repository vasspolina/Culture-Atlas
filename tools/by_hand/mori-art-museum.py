"""Mori Art Museum, Tokyo: the 53rd floor of Roppongi Hills Mori Tower (Kohn Pedersen Fox with The Jerde Partnership,
built 2000 to 2003, opened April 2003), entered through the Museum Cone, the glass drum at the tower's south-east foot.

The museum has no building of its own; it is the crown of the tower, with the Tokyo City View deck on the floor below
and the open Sky Deck on the roof, so the tower is drawn whole. OpenStreetMap maps it as one block of 238 m on an
outline that follows the foot of the tower and its lower floors (way 153924771); the Museum Cone is mapped as its own
outline with the spiral around it. The massing was read from photographs on Wikimedia Commons ("Roppongi Hills Mori
Tower from Tokyo Tower Day cropped.jpg", seen from the east; "Roppongi-Mori-Tower-01.jpg", from the street; "170 days
to Olympics, Roppongi Hills Mori Tower.jpg", the foot at night) and from the GSI aerial photograph, taken almost
straight down, which shows the roof: a rounded square about 96 m across, an octagonal core inside it, the Sky Deck
ring and the heliport. The shaft is a rounded square whose four corners are folded stone-clad "petals"; between them
the glass core bulges out on each side. Near the top the petals' tops slope down towards the middle of each side, so
from any side the crown shows a V of glass between two high corners.

Published: 238 m to the roof, 54 floors above ground, the first six floors retail; the Museum Cone 100 ft (about
30 m) high. Estimated from the aerial photograph: the plan (96 m across, core octagon 75 m, roof deck octagon 57 m,
the Museum Cone 18 m across) and the tower's turn (its sides face about 20, 110, 200 and 290 degrees, taken from the
heliport, which is square to them). Estimated from the photographs: the shaft rising straight to about 195 m, the
petal tops stepping from 236 m at the corners down to 206 m, the glass bands between them to 229 m, the core to 234 m
and the roof deck to 238 m; the lower floors filling the mapped outline to 16 m.

`along` runs east-south-east (bearing 110), square to the east and west faces; `out` runs south-south-west. The
origin is the tower's middle as the aerial photograph shows the roof, 2.5 m east and 1 m south of the pin, which
stands on the tower.
"""
import math

BEARING = 110
HALF = 48.0          # half the width of the shaft
CORE = 37.5          # half the width of the core octagon
DECK = 28.5          # half the width of the roof deck octagon
SHAFT = 195.0        # where the crown starts
BAND = 13.0          # half the width of the glass band in the middle of each side

# the foot of the tower and its lower floors, as OpenStreetMap outlines them (way 153924771)
FOOT = [[139.7297726, 35.6604691], [139.7298074, 35.6604430], [139.7298343, 35.6603863], [139.7298396, 35.6603209],
        [139.7298188, 35.6602581], [139.7297814, 35.6602064], [139.7297216, 35.6601727], [139.7296810, 35.6601562],
        [139.7296482, 35.6601416], [139.7296064, 35.6601297], [139.7294990, 35.6600703], [139.7294051, 35.6600245],
        [139.7293032, 35.6599919], [139.7292066, 35.6599701], [139.7291537, 35.6599474], [139.7291363, 35.6599888],
        [139.7290940, 35.6599875], [139.7290403, 35.6599919], [139.7289840, 35.6600245], [139.7289518, 35.6600224],
        [139.7288955, 35.6600790], [139.7288418, 35.6601444], [139.7288043, 35.6602229], [139.7287828, 35.6603013],
        [139.7287828, 35.6603950], [139.7287828, 35.6604321], [139.7287480, 35.6604757], [139.7287265, 35.6605214],
        [139.7287238, 35.6606020], [139.7287506, 35.6606805], [139.7288123, 35.6607306], [139.7288606, 35.6607459],
        [139.7289464, 35.6607590], [139.7289598, 35.6607617], [139.7290376, 35.6608330], [139.7291530, 35.6608897],
        [139.7292612, 35.6609399], [139.7293550, 35.6609529], [139.7294427, 35.6609573], [139.7294216, 35.6609237],
        [139.7294909, 35.6609159], [139.7295419, 35.6609006], [139.7295902, 35.6608636], [139.7295902, 35.6608854],
        [139.7296545, 35.6608396], [139.7297081, 35.6607679], [139.7297592, 35.6606892], [139.7297671, 35.6606567],
        [139.7297779, 35.6605519], [139.7297726, 35.6604691]]


def rounded_square(half, n=48, power=4.0):
    """A superellipse |a|^p + |o|^p = half^p: a square with rounded corners, as the shaft is in plan."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        pts.append((half * math.copysign(abs(c) ** (2 / power), c), half * math.copysign(abs(s) ** (2 / power), s)))
    return pts


def octagon(half):
    k = half * math.tan(math.pi / 8)
    return [(half, -k), (half, k), (k, half), (-k, half), (-half, k), (-half, -k), (-k, -half), (k, -half)]


def clip(poly, na, no, c):
    """The part of a polygon where na * along + no * out >= c."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = na * p[0] + no * p[1] - c, na * q[0] + no * q[1] - c
        if fp >= 0:
            out.append(p)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def draw(h):
    lat, lon = h.pin
    k = math.cos(math.radians(lat)) * 111320
    s = h.site(BEARING, lat - 1.0 / 111320, lon + 2.5 / k)
    part = h.part
    env = rounded_square(HALF)
    p = []

    # the lower floors on the mapped outline, and the shaft
    p.append(part(FOOT, 0, 16))
    p.append(part(s.ring(env), 0, SHAFT))

    # the crown: the glass core, the glass band down the middle of each side, the corner petals stepping up to the corners
    p.append(part(s.ring(octagon(CORE)), SHAFT, 234))
    p.append(part(s.ring(clip(clip(env, 1, 0, -BAND), -1, 0, -BAND)), SHAFT, 229))
    p.append(part(s.ring(clip(clip(env, 0, 1, -BAND), 0, -1, -BAND)), SHAFT, 229))
    steps = [(BAND, SHAFT, 206), (21.0, 206, 216), (28.0, 216, 226), (34.0, 226, 236)]
    for sa in (1, -1):
        for so in (1, -1):
            for c, base, top in steps:
                p.append(part(s.ring(clip(clip(env, sa, 0, c), 0, so, c)), base, top))

    # the roof deck inside the Sky Deck ring, with the heliport, to 238 m
    p.append(part(s.ring(octagon(DECK)), 234, 238))

    # the Museum Cone, the museum's entrance, 100 ft high, at the tower's south-east foot
    cone = h.site(0, lat - 32.3 / 111320, lon + 66.0 / k)
    p.append(part(cone.circle(0, 0, 9.0, 28), 0, 30))

    mark = [
        '..#.....#..',
        '..##.#.##..',
        '..#######..',
        '..#######..',
        '..#######..',
        '..#######..',
        '..#######..',
        '..#######..',
        '..#######..',
        '..#######.#',
        '.#########.',
    ]
    return {'o': [FOOT, cone.circle(0, 0, 9.0, 28)], 'p': p, 'v': 290, 'g': mark}
