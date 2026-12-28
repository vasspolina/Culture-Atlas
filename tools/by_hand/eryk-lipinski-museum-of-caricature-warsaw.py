"""Eryk Lipinski Museum of Caricature, 11 Kozia Street, Warsaw: a small free-standing house that bends with the street, a long gallery with
a gabled roof and a shorter piece turned to the street line, hipped at the entrance end.

Measured: every wall, eaves and ridge height, from the state's lidar surface (Geoportal, 0.5 m), counted from the street at the door:
eaves 6.1 m, ridge 7.7.
Plan: OpenStreetMap's outline (way 139378330), with the gallery's north wall moved out 0.8 m to where the lidar and the state's aerial show it.
Left out: the recess of the door and its two steps, chimneys, a small canopy at the back.

`along` runs south-east, `out` south-west to the garden; 0, 0 is 52.244975, 21.013182.
"""
from math import atan2, degrees, hypot

B = 126


def draw(h):
    s = h.site(B, 52.244975, 21.013182)
    P = h.part
    p = []

    def plane(pts, a, b, z, slope):
        """A roof slope over pts: height z on the line a-b, falling by `slope` a metre away from it (rising, if below 0)."""
        d = hypot(b[0] - a[0], b[1] - a[1])
        n = (-(b[1] - a[1]) / d, (b[0] - a[0]) / d)
        t = [(x - a[0]) * n[0] + (y - a[1]) * n[1] for x, y in pts]
        if (sum(t) < 0) == (slope > 0):     # n points down the slope
            n, t = (-n[0], -n[1]), [-x for x in t]
        slope = abs(slope)
        hi, lo = z - slope * min(t), z - slope * max(t)
        q = P(s.ring(pts), 0, round(hi, 2), round(hi - lo, 2), 'skillion')
        q[5] = round((B + degrees(atan2(n[1], n[0]))) % 360, 1)
        p.append(q)

    r, w, e = (2.2, -1.5), (-12.3, -1.5), (6.5, 2.5)      # the ridge, its bend first
    n, c, d, g = (1.1, -6.1), (11.1, 2.3), (7.2, 7.0), (.8, 2.1)
    plane([(-12.3, -6.1), n, r, w], w, r, 7.7, .38)
    plane([w, r, g, (-12.3, 2.1)], w, r, 7.7, .43)
    plane([r, n, c, e], r, e, 7.7, .48)
    plane([r, e, d, g], r, e, 7.7, .5)
    plane([c, d, e], c, d, 6.1, -.47)
    return {'o': [s.ring([(-12.3, -6.1), n, c, d, g, (-12.3, 2.1)])], 'p': p, 'v': 306,
            'g': ['...........',
                  '....##.....',
                  '..#######..',
                  '###########',
                  '##.###.####',
                  '###########',
                  '####.###.##',
                  '####.######',
                  '####.######']}
