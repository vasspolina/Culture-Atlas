"""Museo Guttuso, Bagheria: Villa Cattolica, the villa the museum fills. A tall block of three storeys whose two ends are hollowed out in a half circle: in
front with an open double stair up to the main floor, behind with a terrace built across the hollow.
Left out: the ring of low buildings and walls round the garden, and the garden itself.

`along` runs south-east, across the front; `out` runs south-west, out of the front. Ground = the yard at the front door (48.5 m above sea).

Plan and heights are MEASURED: the Region of Sicily's 1:2,000 survey map gives the outline, 19.0 m to the top of the walls and 5.3 m to the terrace; its
1:10,000 map gives 19.9 m for the walls. Drawn at 19 m. In a photograph square to the long side the wall, scaled by its known length, comes to 20 m; in one of the front, to 18 or 19 m.
The roof (a low hip behind the wall top) is from the aerial pictures; its rise, 2.6 m, is estimated. So are the stair's width and steps: its landing
is read at the terrace's height, its ends 7 m each side of the door. The one-storey bases in front of the two front ends are read from the same photograph.
"""
import math


def plane(h, s, base, poly, p, q, z, k):
    """A roof plane over poly: z metres high along the eaves line p-q, rising k metres a metre away from it."""
    size = math.hypot(q[0] - p[0], q[1] - p[1])
    n = ((q[1] - p[1]) / size, -(q[0] - p[0]) / size)
    d = [(a - p[0]) * n[0] + (o - p[1]) * n[1] for a, o in poly]
    if sum(d) < 0:
        n, d = (-n[0], -n[1]), [-x for x in d]
    low, high = round(z + k * min(d), 2), round(z + k * max(d), 2)
    r = h.part(s.ring(poly), min(base, low), high, round(high - low, 2), 'skillion')
    east, north = -n[0] * s.u[0] - n[1] * s.v[0], -n[0] * s.u[1] - n[1] * s.v[1]
    r[5] = round(math.degrees(math.atan2(east, north)) % 360, 1)
    return r


def draw(h):
    s = h.site(139.6, 38.0899, 13.5015)
    back = [(12.9, -13.7), (12.7, -11), (11.4, -9.1), (9.1, -7.3), (5.5, -6.2), (1.4, -6.4), (-2.6, -7.6), (-4.7, -9.5), (-6.1, -12), (-6.5, -14.4)]
    front = [(-6.3, 23.8), (-6.2, 20.5), (-5.2, 16.9), (-3.7, 15), (-1, 13.6), (2.2, 13.2), (6.9, 13.8), (9.6, 15.5), (12.1, 18.2), (12.6, 21), (12.3, 24)]
    L, R = -13.2, 19.3
    top, t, k = 19, 5.3, .8
    body = [(L, -14.3)] + [(L, 24)] + front + [(R, 24.2), (R, -13.6)] + back
    ridge = ((-4, 5), (10, 5))
    def grow(pts, d):                                   # the hollow's edge, moved d into the roof
        return [(a, o + d) for a, o in pts]
    fr, bk = grow(front, -k), grow(back, k)
    l0, l1, r0, r1 = (L + k, -14.3 + k), (L + k, 24 - k), (R - k, -13.6 + k), (R - k, 24.2 - k)
    p = [
        h.part(s.ring(body), 0, top),
        plane(h, s, top, [l0, l1, ridge[0]], l0, l1, top, .31),
        plane(h, s, top, [r0, r1, ridge[1]], r0, r1, top, .307),
        plane(h, s, top, [ridge[1], ridge[0], l1] + fr + [r1], l1, r1, top, .142),
        plane(h, s, top, [ridge[0], ridge[1], r0] + bk + [l0], l0, r0, top, .142),
        # the terrace across the hollow behind
        h.part(s.ring([(L, -14.3), (L + .2, -16.3), (R, -15.5), (R, -13.6)] + back), 0, t),
        # the bases of the two front ends
        h.part(s.ring([(L - 1.6, 21), (L, 21), (L, 24), (-6.3, 23.8), (-6.3, 25.2), (L - 1.6, 25.2)]), 0, t),
        h.part(s.box(12.3, R + .5, 24, 25.4), 0, t),
        # the landing at the door of the main floor
        h.part(s.ring([(.5, 13.3), (5.5, 13.5), (5.5, 18.6), (.5, 18.6)]), 0, t),
    ]
    n = 10
    for side in (-1, 1):
        for i in range(n):
            # a flight on each side, curving forward with the hollow
            a0, a1 = 88 - 72 * i / n, 88 - 72 * (i + 1) / n
            q = []
            for rad, ang in ((7.2, a0), (7.2, a1), (4.7, a1), (4.7, a0)):
                g = math.radians(ang)
                q.append((3 + side * (2.3 + (rad - 2.3) * math.cos(g)), 22.6 - (rad - 1) * math.sin(g)))
            p.append(h.part(s.ring(q), 0, round(t * (1 - (i + .5) / n), 2)))
    o = [(L, -14.3), (L + .2, -16.3), (R, -15.5), (R, 24.2)] + [(12.3, 24)] + front[::-1] + [(L, 24)]
    return {'o': [s.ring(o)], 'p': p, 'v': 49, 'g': [
        '###.....###',
        '####...####',
        '###########',
        '#.#######.#',
        '###.#.#.###',
        '###########',
        '#.###.###.#',
        '#####.#####',
        '####...####',
        '###.#.#.###',
        '##.##.##.##']}
