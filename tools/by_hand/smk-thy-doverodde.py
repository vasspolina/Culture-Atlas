"""SMK Thy, Doverodde: the National Gallery of Denmark's house on the Limfjord (Reiulf Ramstad Arkitekter, opened August 2025).

Four buildings round one yard: the exhibition hall, a 2025 brick building on the footprint of the 1854 warehouse and made of its
bricks; the grain silo of 1962, now a lookout with small display rooms; the farmhouse of 1852 with the cafe and offices; the
ticket office under a Corten steel roof (Wallpaper*, gooood.cn). The timber buildings of the Nature Village are left out.
Measured on the architects' scale drawings (gooood.cn): the hall 37.9 x 9.6 m, eaves 7.5 m, ridge 13 m, the low range behind it
3.8 m; the ticket office 10 m across its roof, eaves 2.4 m, top 7.5 m. Positions: OpenStreetMap's outlines for the hall and the
farmhouse, the architects' site plan for the ticket office and the silo (within about 1.5 m).
The silo's 32 m to its roof is measured from its rows of windows (2.53 m apart on the section) in a drone photograph; the 42 m
published fits the tip of its mast, which is left out. Estimated from photographs: the farmhouse's heights, the silo's roof hut.
`along` runs with the hall, east by south, `out` away from the yard, toward the hall's back.
"""
import math


def draw(h):
    B = 98.4
    s = h.site(B, 56.717, 8.469071)
    p = []

    def add(ring, *r):
        p.append(h.part(ring, *r))

    # The hall and the low range behind it.
    add(s.box(-22.3, 15.6, 6.6, 16.2), 0, 13, 5.5, 'gabled')
    add(s.box(-22, 13.4, 16.2, 21.4), 0, 3.8)
    # The silo: a square shaft with cut corners, turned 20 degrees; the hut on its roof.
    c, r = (10.7, -2.3), math.radians(20)

    def turned(pts):
        return s.ring([(c[0] + x * math.cos(r) - y * math.sin(r), c[1] + x * math.sin(r) + y * math.cos(r)) for x, y in pts])
    q, k = 4.3, 3.5
    add(turned([(-k, -q), (k, -q), (q, -k), (q, k), (k, q), (-k, q), (-q, k), (-q, -k)]), 0, 32)
    add(turned([(-1, -2.6), (3, -2.6), (3, 1.6), (-1, 1.6)]), 32, 34.3)
    # The farmhouse: north range with its wide cross gable, west range.
    add(s.box(-23.4, 17, -39.3, -28.9), 0, 7.6, 4.8, 'gabled')
    add(s.box(-7.4, 2.8, -39.3, -28.9), 0, 7.6, 2.8, 'gabled')
    add(s.box(-23.3, -14.9, -34.1, 1.3), 0, 7, 4.2, 'gabled')
    # The ticket office: walls, and four roof slopes rising to a small flat top.
    a, o = -42.6, -3.8
    add(s.box(a - 4.2, a + 4.2, o - 4.2, o + 4.2), 0, 2.4)
    e, t = 5, 1.3
    for x, y, b in ((1, 0, B), (0, 1, B + 90), (-1, 0, B + 180), (0, -1, B + 270)):
        w = h.part(s.ring([(a + x * e - y * e, o + y * e + x * e), (a + x * e + y * e, o + y * e - x * e),
                           (a + x * t + y * t, o + y * t - x * t), (a + x * t - y * t, o + y * t + x * t)]), 2.4, 7.5, 5.1, 'skillion')
        w[5] = b % 360
        p.append(w)
    add(s.box(a - t, a + t, o - t, o + t), 2.4, 7.5)
    ring = [s.ring([(-22.3, 6.6), (15.6, 6.6), (15.6, 16.2), (13.4, 16.2), (13.4, 21.4), (-22, 21.4), (-22, 16.2), (-22.3, 16.2)]),
            s.ring([(-23.4, -39.3), (17, -39.3), (17, -28.9), (-14.9, -28.9), (-14.9, 1.3), (-23.3, 1.3)]),
            turned([(-q, -q), (q, -q), (q, q), (-q, q)]), s.box(a - 5, a + 5, o - 5, o + 5)]
    mark = ['.......###.',
            '.......#.#.',
            '.......###.',
            '.......#.#.',
            '..#....###.',
            '.###...#.#.',
            '#####..###.',
            '#####..#.#.',
            '#####.#####',
            '#####.#####']
    # From the fjord meadow, into the yard: the hall's gable on the left, the silo, the farmhouse behind.
    return {'o': ring, 'p': p, 'v': 292, 'g': mark}
