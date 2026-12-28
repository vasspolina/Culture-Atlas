"""National Showa Memorial Museum (Showakan), Tokyo, by Kiyonori Kikutake (1999): a windowless metal-ribbed slab with rounded
ends, standing over an open ground level by the moat of the Imperial Palace.

Outline and heights are the city's 3D model's (Project PLATEAU): the rim at 41.2 m, the sunk roof at 37.1 m. OpenStreetMap's
outline agrees with it. The aerial picture shows the rim stepping down inwards all round. The two wide-footed openings under the
wall, on the street and on the moat, are placed and sized from street photographs (estimated: about 9 m high), like the low glass
entrance in the first one.
`along` runs south-east (122 degrees), `out` south-west.
"""
import math

RING = [(5.3, 17.2), (3.4, 18.1), (1, 18.2), (-0.6, 17.4), (-2.3, 15.9), (-9, 0.8), (-9.9, -1.9), (-10, -4.8),
        (-9.7, -7.8), (-8.4, -10.6), (-7.3, -12.1), (12.1, -29.3), (13.9, -29.8), (15.2, -29), (16, -27.8), (16.2, -27.1),
        (16.5, -3.7), (16, -1.5), (13.3, 3.3), (6.2, 16.1)]
STREET, MOAT = (-7.3, -12.1), (-2.3, 15.9)      # the corner each opening is measured from, going round the ring


def draw(h):
    s = h.site(122, 35.69502778, 139.75072222)

    def edge(p, q, d, deep):
        """A point d metres from p towards q, moved `deep` metres into the building."""
        l = math.hypot(q[0] - p[0], q[1] - p[1])
        x, y = (q[0] - p[0]) / l, (q[1] - p[1]) / l
        return (p[0] + x * d - y * deep, p[1] + y * d + x * deep)

    def base(street, moat):
        """The outline with a bite out of it at each opening."""
        r = []
        for i, a in enumerate(RING):
            r.append(a)
            b = RING[(i + 1) % len(RING)]
            for corner, bite, deep in ((STREET, street, 7), (MOAT, moat, 5)):
                if a == corner:
                    r += [edge(a, b, bite[0], 0), edge(a, b, bite[0], deep), edge(a, b, bite[1], deep), edge(a, b, bite[1], 0)]
        return s.ring(r)

    def rim(f0, f1):
        c = (3.4, -5.6)
        g = lambda f: [(c[0] + (a - c[0]) * f, c[1] + (o - c[1]) * f) for a, o in RING + RING[:1]]
        return s.ring(g(f0) + g(f1)[::-1])

    p = []
    for k in range(4):       # the ribbed feet lean in towards the top of each opening
        t = k / 3
        p.append(h.part(base((1.5 + 3.5 * t, 16.5 - 4.5 * t), (2.5 + 2.5 * t, 13 - 2.5 * t)), 2.3 * k, 2.3 * (k + 1)))
    p += [
        h.part(s.ring(RING), 9.2, 37.1),
        h.part(rim(1, 0.92), 37.1, 41.2),
        h.part(rim(0.92, 0.85), 37.1, 39.9),
        h.part(rim(0.85, 0.78), 37.1, 38.6),
        h.part(s.ring([edge(STREET, (12.1, -29.3), d, i) for d, i in ((2, -2), (16, -2), (16, 6.9), (2, 6.9))]), 0, 3.8),
    ]
    mark = ['.#########.',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '#####...###',
            '####.....##',
            '###......##']
    return {'o': [s.ring(RING)], 'p': p, 'v': 195, 'g': mark}
