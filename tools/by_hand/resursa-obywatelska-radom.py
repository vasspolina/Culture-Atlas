"""Resursa Obywatelska, 16 Malczewskiego Street, Radom: a tall hall with a temple front and a balcony porch, between two low wings that open
like a fan along the two streets.

Measured: every wall, eaves and ridge height, from the state's lidar surface (Geoportal, 0.5 m), counted from the paving before the front:
hall eaves 10.8 m and ridge 13.3, stage at the back 12.6 and 15.6, wings' eaves 5.3 and tallest points 9.3, porch deck 5.4 and parapet 6.3.
Plan: OpenStreetMap's outlines (ways 672487113, 672487116, 199678966), with the hall's north wall moved out about 2 m to where the lidar
and the state's aerial both show it.
Estimated: the steps before the porch (1 m high).
Left out: the statues on the gable, chimneys, roof lights, window frames, a low ramp behind the stage.

`along` runs north-east from the front into the building, `out` south-east; 0, 0 is 51.40414, 21.15017.
"""
from math import atan2, degrees, hypot

B = 45


def draw(h):
    s = h.site(B, 51.40414, 21.15017)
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

    # the hall and, behind it, the stage
    r0, r1 = (-8.85, -1.5), (20.5, .4)
    plane([(-8.4, -8.2), (20.5, -5.8), r1, r0], r0, r1, 13.3, .38)
    plane([r0, r1, (20.5, 6.6), (-9.3, 5.3)], r0, r1, 13.3, .38)
    r0, r1 = (20.5, .8), (31.7, 1.7)
    plane([(20.5, -5.4), (32.1, -4.0), r1, r0], r0, r1, 15.6, .49)
    plane([r0, r1, (31.2, 8.7), (20.5, 7.4)], r0, r1, 15.6, .45)

    # the porch, its balcony and steps
    porch = [(-8.5, -5.4), (-12.5, -6.0), (-13.2, 1.9), (-9.1, 2.5)]
    p.append(P(s.ring(porch), 0, 5.4))
    p.append(P(s.ring(porch + [(-9.07, 2.15), (-12.8, 1.6), (-12.2, -5.65), (-8.5, -5.1)]), 5.4, 6.3))
    p.append(P(s.ring([(-12.55, -5.3), (-13.6, -5.4), (-14.2, 1.2), (-13.15, 1.3)]), 0, 1.0))
    p.append(P(s.ring([(-13.6, -5.4), (-14.5, -5.5), (-15.1, 1.1), (-14.2, 1.2)]), 0, .5))

    # the north wing: a deep front room, then an arm along the street
    A, E, K = (-6.3, -19.4), (26.3, -25.4), (28.5, -16.6)
    C, D, G, F = (.5, -8.0), (.5, -13.2), (5.0, -17.9), (24.6, -21.4)
    plane([A, D, C, (-7.2, -8.0)], A, (-7.2, -8.0), 5.3, -.56)
    plane([A, E, F, G, D], A, E, 5.3, -.53)
    plane([D, G, (7.1, -15.5), (7.1, -7.0), C], D, C, 9.4, .6)
    plane([G, (20.1, -20.6), (19.9, -13.6), (12.0, -11.2), (7.1, -10.6)], G, F, 7.3, .5)
    plane([(20.1, -20.6), F, K, (19.9, -15.9)], G, F, 7.3, .5)
    plane([E, K, F], E, K, 5.2, -.5)

    # the south wing
    A, B1, E, K, J = (-9.4, 15.6), (-8.7, 5.4), (27.7, 28.8), (30.8, 20.6), (5.0, 11.6)
    C, D, G, F = (-1.0, 5.6), (-1.0, 11.7), (1.4, 14.5), (25.3, 23.0)
    plane([B1, C, D, A], B1, A, 5.3, -.52)
    plane([A, D, G, F, E], A, E, 5.3, -.53)
    plane([C, (5.5, 5.9), J, G, D], C, D, 9.2, .62)
    plane([G, J, K, F], G, F, 7.7, .58)
    plane([E, F, K], E, K, 5.3, -.5)

    # flat-roofed rooms against the stage
    p.append(P(s.ring([(17.7, 7.1), (30.9, 8.7), (30.6, 13.2), (17.4, 12.2)]), 0, 4.9))
    p.append(P(s.ring([(19.4, -10.4), (27.5, -9.6), (26.8, -4.6), (19.4, -5.5)]), 0, 4.9))

    o = [(-8.4, -8.2), (-7.2, -8.2), (-6.3, -19.4), (26.3, -25.4), (28.5, -16.6), (19.9, -15.9), (19.9, -13.6), (12.0, -11.2), (7.1, -10.6),
         (7.1, -6.9), (19.4, -5.9), (19.4, -10.4), (27.5, -9.6), (26.8, -4.6), (32.1, -4.0), (31.2, 8.7), (30.9, 8.7), (30.6, 13.2),
         (17.4, 12.2), (17.7, 6.5), (5.5, 5.9), (5.0, 11.6), (30.8, 20.6), (27.7, 28.8), (-9.4, 15.6), (-8.7, 5.3), (-9.3, 5.3)]
    return {'o': [s.ring(o + [(-9.1, 2.5), (-13.2, 1.9), (-12.5, -6.0), (-8.5, -5.4)])], 'p': p, 'v': 45,
            'g': ['.....#.....',
                  '...#####...',
                  '..#######..',
                  '..#.#.#.#..',
                  '..#.#.#.#..',
                  '###########',
                  '###########',
                  '#.#######.#',
                  '#.##.#.##.#',
                  '#.##.#.##.#']}
