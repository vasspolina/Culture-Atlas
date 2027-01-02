"""Casa Museo Fantoni, Rovetta: the sculptors' house and workshop, one L-shaped building of several joined houses: a long range on Via Fantoni, taller at
its north-east corner, and a low wing down the side street; the yard behind has an arcade along the long range.

`along` runs east with Via Fantoni, `out` runs south into the yard. Ground = the yard. Via Fantoni lies about 3 m higher, so that front shows some
10 m less than here; its two outside stairs are left out for that reason.

Plan and eaves are MEASURED: the Region of Lombardy's town map gives the outline, 12.96 m for the long range (from the yard: four levels, as the regional
catalogue lists) and 7.2 m for the wing. The 1.5 m the corner house stands above it, and its ridge, are from street photographs and the
aerial picture. The arcade's bays (6.5 m) come from a yard photograph whose camera was fitted to the plan. Estimated: the roofs' slope, so the ridges;
the arcade's depth and its height, 4 m. West end: where the survey and OpenStreetMap both part this house from the next.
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
    s = h.site(90, 45.89086, 9.98738)
    e, k, up, v = 13, .34, 4, 1
    W, E, c = -6.1, 37.7, 27.5
    n0, n1, n2 = (W, 5.4), (c, 1.6), (E, 1.1)            # the street wall
    y0, y1, y2 = (-4.1, 20.8), (29.5, 17.1), (E, 16.8)   # the yard wall
    r0, r1 = (W + 1, 13.1), (c, 9.4)                     # the long range's ridge
    inner = [(-1.9, 15.4), (25, 12.3)]                   # the arcade's back wall
    p = [
        h.part(s.ring([n0, n1, (c, 17.3), (25, 17.6), inner[1], inner[0], (-1.9, 20.9), y0]), 0, e),
        h.part(s.ring([inner[0], inner[1], (25, 17.6), (10.2, 18.9), (10.2, 19.4), (-1.9, 21.3)]), up, e),
        plane(h, s, e, [(W, 5.4 - v), (c, 1.6 - v), r1, r0], (W, 5.4 - v), (c, 1.6 - v), e, k),
        plane(h, s, e, [(-4.1, 20.9 + v), (c, 17.3 + v), r1, r0], (-4.1, 20.9 + v), (c, 17.3 + v), e, k),
        # the corner house
        h.part(s.ring([n1, n2, (E, 7.2), (c, 7.2)]), 0, e + 1.5),
        h.part(s.ring([(c, 7.2), (E, 7.2), y2, (c, 17.3)]), 0, e),
        plane(h, s, e + 1.5, [(c, 1.6 - v), (E + v, 1.1 - v), (E + v, 7.2), (c, 7.2)], (c, 1.6 - v), (E + v, 1.1 - v), e + 1.5, .29),
        plane(h, s, e, [(c, 7.2), (E + v, 7.2), (E + v, 16.8 + v), (c, 17.3 + v)], (c, 17.3 + v), (E + v, 16.8 + v), e, k),
        # the wing
        h.part(s.ring([y1, (28.5, 28.4), (29.3, 30.4), (35.7, 30), (37.5, 17)]), 0, 7.2),
        plane(h, s, 7.2, [(28.5, 17.2), (33.3, 17), (32.4, 31), (28, 31)], (28.5, 17.2), (27.7, 31), 7.2, .34),
        plane(h, s, 7.2, [(33.3, 17), (38.1, 17), (36.4, 31), (32.4, 31)], (38.1, 17), (36.4, 31), 7.2, .34),
    ]
    for i in range(5):
        a = 25 - .4 - 6.5 * i
        o = 17.6 + (25 - a) * .115
        p.append(h.part(s.box(a - .4, a + .4, o - .8, o), 0, up))
    o = [n0, n1, n2, y2, (35.7, 30), (29.3, 30.4), (28.5, 28.4), y1, (10.2, 18.9), (10.2, 19.4), (-1.9, 21.3), y0]
    return {'o': [s.ring(o)], 'p': p, 'v': 15, 'g': [
        '........###',
        '###########',
        '#.#.#.#.###',
        '###########',
        '#.#.#.#.###',
        '###########',
        '#.#.#.#####',
        '########.#.',
        '#...#...###',
        '#...#...#.#',
        '#...#...###']}
