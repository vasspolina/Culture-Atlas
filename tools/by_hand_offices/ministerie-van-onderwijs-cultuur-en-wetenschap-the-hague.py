"""Rijnstraat 50, The Hague: the Hoftoren (Kohn Pedersen Fox, 2003), with the Dutch Ministry of Education, Culture and Science.

Plan: OpenStreetMap's tower, wing and low hall. Heights: 142 m to the tip, the top floor at 107 m (Wikipedia); the rest from the
Dutch survey 3D BAG (pand 0518100001749878): the tower's slanting top from 126 m down to 95 m, the wing from 67 m down to
57 m, the strip along the wing's southeast side from 58 m to 50 m, the hall 9 m.
From photographs (Commons, "Hoftoren 1", "Den Haag, Hoftoren vanaf Laan van Reagan en Gorbatsjov", "Hoftoren-Den Haag"): the
crown of open fins, the two blades of the narrow northwest end, the taller one carrying the tip, the brace between them.
Estimated from those photographs: the lower blade's height (131 m), the thickness of both, the spacing of the fins. The crown,
open to the sky, is drawn closed. One line for every three storeys. `along` is metres east of the point, `out` metres south.
"""
import math

TOWER = [(-57.9, -30.9), (-49.8, -41.1), (-50.2, -42.5), (-48.7, -43.8), (-47.9, -43.5), (-37.1, -57.2), (-34.0, -59.6), (-31.3, -61.0),
         (-28.2, -60.2), (-23.1, -56.0), (-19.1, -61.4), (-8.0, -52.7), (-14.2, -45.0), (-16.2, -43.7), (-15.5, -42.6), (-34.6, -27.3),
         (-36.6, -25.4), (-39.3, -24.4), (-41.0, -24.3), (-54.0, -25.3), (-52.8, -25.9)]
WING = [(-14.2, -45.0), (-8.0, -52.7), (21.4, -29.3), (20.8, -21.8), (12.2, -7.8), (12.6, -6.5), (11.9, -5.5), (10.5, -5.3), (9.3, -3.1),
        (9.8, -1.5), (8.5, -0.3), (7.8, -0.6), (-5.6, 21.3), (-7.7, 23.9), (-10.8, 26.1), (-14.7, 26.6), (-15.2, 17.7), (-14.7, 12.0),
        (-13.5, 7.5), (-11.0, 3.4), (-1.6, -12.4), (-0.4, -15.9), (-0.6, -19.4), (-2.9, -24.4), (-13.1, -39.8), (-13.0, -43.8)]


def draw(h):
    s = h.site(90, 52.080961, 4.322381)
    part = h.part
    def ring(pts):
        return s.ring([(x, -y) for x, y in pts])
    def slanted(pts, base, low, high, falls):
        q = part(ring(pts), base, high, high - low, 'skillion')
        q[5] = falls
        return q
    def reach(pts, falls):
        d = (math.sin(math.radians(falls)), math.cos(math.radians(falls)))
        t = [x * d[0] + y * d[1] for x, y in pts]
        return d, min(t), max(t)
    p = []
    cuts = [0, 7.5, 18.3, 29.1, 39.9, 50.7, 61.5, 72.3, 83.1, 93.9]
    for a, b in zip(cuts, cuts[1:]):
        p.append(part(ring(TOWER), a, b))
    p.append(slanted(TOWER, 93.9, 95, 126, 120))
    d, lo, hi = reach(TOWER, 120)
    def crown(x, y):
        return 126 - 31 * (x * d[0] + y * d[1] - lo) / (hi - lo)
    def fins(line, gap, deep, base):
        """Posts along a run of wall, each up to the slanting top."""
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            n = math.hypot(x1 - x0, y1 - y0)
            ux, uy = (x1 - x0) / n, (y1 - y0) / n
            for i in range(int(n / gap)):
                t = gap * (i + 0.5)
                x, y = x0 + ux * t, y0 + uy * t
                p.append(part(ring([(x + ux * a - uy * b, y + uy * a + ux * b) for a, b in ((-0.25, 0), (0.25, 0), (0.25, deep), (-0.25, deep))]),
                              base, round(crown(x, y) + 0.4, 1)))
    fins([(-16.0, -42.2), (-34.6, -27.3), (-39.3, -24.4), (-52.0, -25.2)], 2.6, -0.45, 93.9)
    fins([(-46.0, -46.0), (-37.1, -57.2), (-31.3, -61.0)], 2.6, -0.45, 93.9)
    # The two blades of the northwest end and the brace between them.
    p.append(slanted([(-54.9, -24.8), (-49.6, -24.4), (-49.6, -25.3), (-54.9, -25.9)], 0, 122, 131, 94))
    p.append(slanted([(-60.0, -28.8), (-59.1, -28.2), (-54.0, -34.6), (-54.9, -35.3)], 0, 123, 142, 141.7))
    for i in range(6):
        f = i / 6
        x, y, z = -55.0 - 4.4 * f, -26.0 - 2.9 * f, 129 + 11 * f
        p.append(part(ring([(x - 0.75, y - 0.65), (x + 0.1, y), (x - 0.1, y + 0.3), (x - 0.95, y - 0.35)]), round(z, 1), round(z + 1.9, 1)))
    # The wing, its strip of glass, the lift tower and the low hall.
    for a, b in zip([0, 7.5, 18.3, 29.1, 39.9], [7.5, 18.3, 29.1, 39.9, 50.7]):
        p.append(part(ring(WING), a, b))
    p.append(slanted(WING, 50.7, 57, 67, 186))
    p.append(slanted([(21.4, -29.3), (27.2, -36.6), (12.6, -48.2), (10.0, -45.3), (0.5, -52.7), (-3.2, -48.9)], 0, 50, 58, 141.7))
    p.append(part(ring([(9, -24.4), (3.6, -32), (8.4, -38.6), (15.6, -32.7)]), 56, 63))
    p.append(part(ring([(-8.0, -52.7), (0.5, -52.7), (2.9, -55.8), (-14.4, -69.5), (-27.3, -79.6), (-33.9, -73.6), (-19.1, -61.4)]), 0, 9))
    p.append(part(ring([(-4.0, -55.0), (-2.0, -50.0), (0.5, -52.7), (2.0, -56.4), (-2.0, -60.2)]), 9, 17))
    mark = ['#..........',
            '##.........',
            '###........',
            '####.......',
            '#.#.#......',
            '#####......',
            '#.#.#......',
            '#####..####',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#']
    whole = [(-60.0, -28.8), (-59.1, -28.2), (-52.8, -25.9), (-54.6, -25.3), (-41.0, -24.3), (-36.6, -25.4), (-15.5, -42.6), (-13.1, -43.8), (-13.1, -39.8),
             (-2.9, -24.4), (-0.6, -19.4), (-0.4, -15.9), (-1.6, -12.4), (-13.5, 7.5), (-15.2, 17.7), (-14.7, 26.6), (-10.8, 26.1), (-5.6, 21.3), (7.8, -0.6),
             (12.2, -7.8), (20.8, -21.8), (21.4, -29.3), (27.2, -36.6), (12.6, -48.2), (2.9, -55.8), (-27.3, -79.6), (-33.9, -73.6), (-19.1, -61.4), (-23.1, -56.0),
             (-28.2, -60.2), (-31.3, -61.0), (-37.1, -57.2), (-47.9, -43.5), (-50.2, -42.5)]
    return {'o': [ring(whole)], 'p': p, 'v': 160, 'g': mark}
