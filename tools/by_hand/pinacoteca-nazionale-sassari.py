"""Pinacoteca Nazionale, Sassari: the former Jesuit college Canopoleno (about 1600), four storeys round a court beside the church of Santa Caterina, with
the lower range on the square and the one on Via Canopolo that the Region's map gives to the museum with it. Left out: the church, and the small
houses at the south end of the same block.

`along` runs south-east, in from the square; `out` runs south-west, the front being at along -14.4. Ground = the square at the entrance; the court
and Via Canopolo lie 2.4 m higher.

Plan: the Region of Sardinia's 1:10,000 map. All heights and the roofs' shapes are MEASURED: the Region's 1 m surface model, less 207.0 m (the pavement at the
door). Eaves on the square 13.3 m, front ridge 14.7, rear range 15.9 and 17.1, low range 5.7 and 6.9. Street photographs show the same four storeys.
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
    s = h.site(121, 40.72718, 8.55966)
    x0, y0, y1, u = -14.5, -22.8, 6.3, 20.2
    rf, rs = -8.5, -1.2                                  # ridges: front range (along), south range (out)
    A, B, C = (x0, y0), (x0, y1), (rf, rs)
    p = [
        # front range, hipped at its north end
        plane(h, s, 0, [A, B, C, (rf, y0 + 5.5)], A, B, 13.2, .25),
        plane(h, s, 0, [A, (rf, y0 + 5.5), (-3.7, y0)], A, (-3.7, y0), 13.2, .27),
        plane(h, s, 0, [(rf, y0 + 5.5), (-3.7, y0), (-3.7, -9.2), C], (-3.7, y0), (-3.7, -9.2), 13.5, .25),
        # the lower strip along the court
        plane(h, s, 0, [(-3.7, y0), (1.9, y0), (1.9, -9.2), (-3.7, -9.2)], (1.9, y0), (1.9, -9.2), 9.7, .09),
        # south range
        plane(h, s, 0, [C, (-3.7, -9.2), (u, -9.2), (u, rs)], (-3.7, -9.2), (u, -9.2), 13.2, .215),
        plane(h, s, 0, [B, (16.5, y1), (16.5, rs), C], B, (16.5, y1), 13.3, .22),
        # rear range
        plane(h, s, 0, [(u, y0), (26, y0), (26, .9), (u, .9)], (u, y0), (u, .9), 15.9, .2),
        plane(h, s, 0, [(16.5, .9), (26, .9), (26, 8.7), (16.5, 8.7)], (16.5, .9), (16.5, 8.7), 15.7, .155),
        plane(h, s, 0, [(26, y0), (32.9, y0), (32.9, 8.7), (26, 8.7)], (32.9, y0), (32.9, 8.7), 15.7, .2),
        # its lower part on Via Canopolo
        plane(h, s, 0, [(16.7, 8.7), (25, 8.7), (25, 33.5), (19, 33.5)], (16.7, 8.7), (19, 33.5), 10.9, .24),
        plane(h, s, 0, [(25, 8.7), (33, 8.7), (32.5, 33.5), (25, 33.5)], (33, 8.7), (32.5, 33.5), 11.1, .2),
        # the low range on the square
        plane(h, s, 0, [(x0, y1), (-7.7, y1), (-7.7, 36.1), (x0, 36)], (x0, y1), (x0, 36), 5.6, .19),
        plane(h, s, 0, [(-7.7, y1), (-2.6, y1), (-2.8, 22.9), (2.2, 22.9), (2.3, 33.3), (-5.2, 36.1), (-7.7, 36.1)], (2.3, 22.9), (2.3, 33.3), 5.2, .168),
    ]
    o = [(x0, y0), (1.9, y0), (1.9, -9.2), (u, -9.2), (u, y0), (32.9, y0), (33, 8.7), (32.5, 33.5), (19, 33.5), (16.7, 8.7),
         (16.5, y1), (-2.6, y1), (-2.8, 22.9), (2.2, 22.9), (2.3, 33.3), (-5.2, 36.1), (x0, 36)]
    return {'o': [s.ring(o)], 'p': p, 'v': 88, 'g': [
        '#######....',
        '#######....',
        '#.#.#.#....',
        '#######....',
        '#.#.#.#....',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '####.####.#',
        '####.####.#']}
