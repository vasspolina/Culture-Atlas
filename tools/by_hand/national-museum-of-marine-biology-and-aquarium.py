"""National Museum of Marine Biology and Aquarium, Checheng, Pingtung: three aquarium halls by the sea and a visitor centre.

The main building is one chain under curved metal roofs: the Coral Kingdom hall at the north with a rounded outer wall,
a low link, the tall lobby with its vault, and the Waters of Taiwan hall at the south, with flat-roofed offices on the
landward side. The Waters of the World hall stands apart to the north under a silver roof; the visitor centre, to the
east, is a curved block under a row of radiating vaults, with a canopy along its front.

The plans are read from an Esri satellite picture of 21 November 2025 and checked against OpenStreetMap, which names
every hall. Seen in photographs: the visitor centre's front, the lobby's glass front and its red entrance, and the whole main
building from the air from the north-east. The Waters of the World was seen only from above.
No height is published. The rims of the Coral Kingdom (about 10.5 m) and Waters of the World (10 m), the lobby (about 15 m) and the
visitor centre's drum (10 m) come from their shadows; its vaults (9 m) from people at
the doors. The offices (9.5 m) are read from the air photograph: three storeys, nearly as tall as the Coral Kingdom's rim. How the roofs
rise and fall between, and the height of the Waters of Taiwan, are estimates, drawn in steps. The oval ring on the
Waters of the World's roof, the whale pool and the Whale Explorium farther south are left out.
Measured from the main building, not from the record's pin, which is on the plaza about 80 m to the east.
`along` runs east, `out` south.
"""
import math


def cut(pts, d, lo, hi):
    """The slice of an outline between two distances along the direction d."""
    for sign, lim in ((1, lo), (-1, -hi)):
        f = [sign * (x * d[0] + y * d[1]) - lim for x, y in pts]
        got = []
        for i, (x, y) in enumerate(pts):
            (u, v), a, b = pts[i - 1], f[i - 1], f[i]
            if (a < 0) != (b < 0):
                t = a / (a - b)
                got.append((u + (x - u) * t, v + (y - v) * t))
            if b >= 0:
                got.append((x, y))
        pts = got
    return pts


def draw(h):
    s = h.site(90, 22.0465, 120.6970)
    part, ring = h.part, s.ring
    p = []

    def wave(pts, turn, tops):
        """A hall under a roof that rises and falls across the direction `turn` (degrees north of east)."""
        d = (math.cos(math.radians(turn)), -math.sin(math.radians(turn)))
        tops = [round(b + (c - b) * k, 1) for b, c in zip(tops, tops[1:]) for k in (0, .5)] + tops[-1:]
        u = [x * d[0] + y * d[1] for x, y in pts]
        a, w = min(u), (max(u) - min(u)) / len(tops)
        for i, top in enumerate(tops):
            p.append(part(ring(cut(pts, d, a + i * w, a + (i + 1) * w)), 0, top))

    coral = [(-95, -37), (-86, -47), (-72, -58), (-55, -69), (-40, -75), (-27, -77), (-16, -76), (-9, -66), (-3, -47), (0, -27), (-60, 5), (-68, 3), (-78, -6)]
    link = [(-37, -7), (0, -27), (8, 6), (-36, 11)]
    lobby = [(-57, 24), (16, 7), (28, 34), (-46, 48)]
    taiwan = [(-58, 70), (-46, 48), (16, 36), (28, 91), (12, 111), (-30, 121), (-45, 120)]
    offices = [(0, -36), (47, -61), (56, -44), (45, -36), (52, -15), (43, -6), (9, 6)]
    world = [(-139, -183), (-82, -185), (-64, -186), (-52, -193), (-32, -203), (0, -212), (8, -189), (14, -159), (18, -130), (-22, -125), (-37, -117),
             (-50, -107), (-60, -121), (-70, -135), (-82, -143), (-97, -144), (-112, -139), (-118, -139)]
    wave(coral, 30, [6.6, 8.6, 10.0, 10.6, 10.6, 10.2])
    p.append(part(ring(link), 0, 8.0))
    wave(lobby, 13, [10.5, 12.6, 14.2, 15.0, 14.4, 12.6, 9.6])
    wave(taiwan, 13, [8.4, 9.6, 10.4, 10.6, 10.2, 8.8, 6.6])
    p.append(part(ring(offices), 0, 9.5))
    wave(world, 0, [9.4, 10.2, 10.6, 10.2, 10.2, 10.8, 11.2, 10.8])

    # The visitor centre, laid out on arcs about one point to the north.
    def sector(r0, r1, t0, t1, n=3):
        def at(r, t):
            return (205 + r * math.sin(math.radians(t)), -63 + r * math.cos(math.radians(t)))
        ts = [t0 + (t1 - t0) * i / n for i in range(n + 1)]
        return [at(r1, t) for t in ts] + [at(r0, t) for t in reversed(ts)]
    for i in range(5):
        t = -20 + i * 10.8
        p.append(part(ring(sector(84, 112, t, t + 10.8, 2)), 0, 7.2))
        p.append(part(ring(sector(84, 112, t, t + 10.8, 1)), 7.2, 9.0, 1.8, 'round'))
    p.append(part(ring(sector(74, 84, -20, 33, 10)), 4.4, 4.9))
    p.append(part(ring(sector(96, 112, -39, -20, 3)), 0, 5.0))
    p.append(part(s.circle(165, 27, 8.6, 16), 0, 10.0))

    mark = ['...........',
            '...####....',
            '.########..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    main = [(-95, -37), (-86, -47), (-72, -58), (-55, -69), (-40, -75), (-27, -77), (-16, -76), (-9, -66), (-3, -47), (0, -36), (47, -61), (56, -44),
            (45, -36), (52, -15), (43, -6), (15, 5), (28, 34), (17, 37), (28, 91), (12, 111), (-30, 121), (-45, 120), (-58, 70), (-46, 48), (-57, 24),
            (-36, 19), (-37, -7), (-60, 5), (-68, 3), (-78, -6)]
    return {'o': [ring(main), ring(world), ring(sector(74, 112, -20, 34, 10)), ring(sector(96, 112, -39, -20, 3))], 'p': p, 'v': 285, 'g': mark}
