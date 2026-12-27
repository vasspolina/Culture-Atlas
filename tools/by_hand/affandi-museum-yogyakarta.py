"""Affandi Museum, Jalan Laksda Adisucipto, Yogyakarta: the painter's own galleries, house and studio on the river bank.

A small compound designed by Affandi himself under roofs shaped like banana leaves. Gallery I is the long low leaf on the
west, Gallery II the taller curved concrete hall across the north, Gallery III the hall on the east whose roof climbs to a
prow; two round towers with cone hats stand by it. In the middle his stilt house (now the cafe) and a small raised hut;
by the street a broad red leaf roof. From photographs on Wikimedia Commons (Gallery II's front, the towers and Gallery
III from the south), asiaforvisitors.com and realjourneytravels.com, and Esri's satellite picture. Places are
OpenStreetMap's, whose shapes match the satellite picture once that is moved 10 m; the leaf roofs' ridges are read off it.
Heights are estimates from doors, people and a car in the photographs, except the towers' 12 m, OpenStreetMap's figure.
Which gallery is which on the west and north is worked out from those views. Two small roofs by the street are left out.
`along` runs east, `out` runs south to the street.
"""
import math


def draw(h):
    s = h.site(90, -7.7827, 110.3963)
    p = []

    def leaf(a, b, w, z0, z1, peak, flat, n=5):
        """A leaf-shaped roof from tip a to tip b, w to each side; it is highest at `peak` (0 to 1) along its length, and at
        the top it keeps `flat` of its width (0: a sharp ridge)."""
        length = math.dist(a, b)
        u = ((b[0] - a[0]) / length, (b[1] - a[1]) / length)
        for i in range(n):
            t = (i + (0.15 if i == 0 else 0.5)) / n
            lo, hi = peak * t, 1 - (1 - peak) * t
            half = w * (1 - (1 - flat) * t)
            side = []
            for j in range(9):
                f = j / 8
                x = (lo + (hi - lo) * f) * length
                y = half * math.sin(math.pi * f) ** 0.7 if 0 < j < 8 else 0.0
                side.append((x, y))
            pts = [(a[0] + u[0] * x - u[1] * y, a[1] + u[1] * x + u[0] * y) for x, y in side]
            pts += [(a[0] + u[0] * x + u[1] * y, a[1] + u[1] * x - u[0] * y) for x, y in side[-2:0:-1]]
            p.append(h.part(s.ring(pts), round(z0 + (z1 - z0) * i / n, 2), round(z0 + (z1 - z0) * (i + 1) / n, 2)))

    # Gallery I, the long leaf on the west: lowest at its north tip, humped towards the street.
    p.append(h.part(s.ring(G1), 0, 3.6))
    leaf((-38.5, 24), (-13.5, -11), 7.0, 3.6, 7.6, 0.25, 0.35)
    # Gallery II, across the north: concrete walls that rise in one curve under the leaf.
    p.append(h.part(s.ring(G2), 0, 6.0))
    leaf((-13.5, -18.8), (17.5, -20.4), 5.2, 6.0, 10.5, 0.35, 0.6)
    # Gallery III on the east: three storeys, the roof climbing to a prow at the south-east.
    p.append(h.part(s.ring(G3), 0, 8.0))
    leaf((16.5, -21), (36, -0.5), 6.6, 8.0, 12.2, 1.0, 0.3)
    # The two round towers: one of concrete with open balconies, one an open steel cage round a stair.
    for a, o, solid in ((16.9, -13.8, True), (26.2, 2.8, False)):
        if solid:
            p.append(h.part(s.circle(a, o, 3.1, 20), 0, 4.2))
            p.append(h.part(s.circle(a, o, 2.3, 16), 4.2, 6.4))
        else:
            p.append(h.part(s.circle(a, o, 3.1, 20), 3.6, 4.2))
            for k in range(6):
                x = math.radians(60 * k)
                p.append(h.part(s.circle(a + 2.8 * math.cos(x), o + 2.8 * math.sin(x), 0.15, 6), 0, 8.4))
        p.append(h.part(s.circle(a, o, 3.1, 20), 6.4, 6.8))
        p.append(h.part(s.circle(a, o, 0.4, 8), 0 if not solid else 6.8, 8.6))
        p.append(h.part(s.circle(a, o, 3.6, 24), 8.4, 9.6, 1.0, 'cone'))
        p.append(h.part(s.circle(a, o, 1.9, 20), 9.0, 12.4, 3.4, 'cone'))
    # The stilt house in the middle: leaning posts, a raised floor and the first leaf roof.
    for a, o in ((-6.5, -5), (-6, 3), (1.2, -3.5), (1.8, 4), (-3.4, -6.5), (-0.6, 6.5)):
        p.append(h.part(s.circle(a, o, 0.3, 8), 0, 5.8))
    p.append(h.part(s.ring([(-5.5, -4.5), (-0.6, -5.2), (1.0, 3.5), (-4.0, 4.4)]), 2.8, 6.0))
    leaf((-5.4, -11.5), (0.6, 9.5), 6.0, 5.6, 9.6, 0.5, 0.05, 6)
    # The raised hut beside it.
    p.append(h.part(s.ring([(6.5, 6), (12.6, 5), (15.5, 0.2), (12, -1.4), (8.6, 1.2)]), 0.8, 3.0))
    leaf((4.0, 8.4), (17.0, -2.6), 3.6, 2.9, 5.0, 0.5, 0.1, 3)
    # The broad red leaf roof by the street.
    p.append(h.part(s.ring(RED), 0, 3.0))
    leaf((2.0, 20.5), (26.5, 30.5), 8.6, 3.0, 7.0, 0.5, 0.05)
    # The compound's ground, inside OpenStreetMap's museum boundary.
    o = s.ring([(-38, 26), (-39, 13), (-29, -6), (-13, -19), (-2, -25), (16, -21), (28, -19), (35, -9), (33, 6), (28, 22), (27, 31), (16, 38),
                (3, 29), (-10, 8), (-30, 27)])
    mark = ['.........#.',
            '...#.....#.',
            '..###...###',
            '.#####.####',
            '#######.#..',
            '#######.#..',
            '.#.#.#.####',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.######']
    return {'o': [o], 'p': p, 'v': 25, 'g': mark}


# The mapped outlines of the galleries, in this frame.
G1 = [(-14.0, -6.3), (-13.4, -4.0), (-31.0, 25.6), (-33.8, 25.8), (-39.1, 22.0), (-38.1, 13.2), (-29.2, -4.5), (-21.4, -10.9)]
G2 = [(16.2, -20.1), (12.5, -16.2), (-4.2, -16.1), (-12.1, -17.7), (-6.7, -24.1), (-2.0, -25.1), (2.7, -24.3), (9.5, -22.4)]
G3 = [(34.8, -4.8), (32.2, 0.1), (24.6, -1.0), (18.4, -5.7), (17.2, -10.5), (19.6, -15.5), (18.0, -20.8), (28.0, -18.6), (32.3, -14.0),
      (35.1, -9.0)]
RED = [(3.1, 24.2), (6.1, 20.3), (12.7, 18.5), (21.4, 18.5), (26.2, 24.1), (27.0, 29.0), (21.4, 34.0), (13.3, 33.5), (6.7, 31.5), (3.4, 28.8)]
