"""Palazzo Collicola, Spoleto: the town's gallery of modern art (Galleria Carandente) and the state apartment fill the palace. A long front of three
storeys on Piazza Collicola, two wings behind, and between them a court with an arcade under two glazed galleries.
Left out: the plainer house joined to the north wing's back corner, which OpenStreetMap maps with the palace: its use is not known.

`along` runs north-north-east with the front, `out` runs towards the piazza. Ground = the piazza at the entrance; it falls 1 to 2 m to both ends.

Plan: OpenStreetMap, checked on the aerial picture. No survey is open. Eaves 14.6 m, read twice: from a straight view of the court, whose width is known from
the plan (14.6 m), and from a street photograph whose camera was fitted to the plan (14.2 to 15 m). The arcade's height and its eight arches are
read from the court view. Estimated: the roofs' slope, so the ridges, 2.7 m over the eaves. The roofs' shapes are from the aerial picture.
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
    s = h.site(22.8, 42.734974, 12.73434)
    e, k, v, up, rz = 14.6, .3, .9, 4.4, -8.1
    s0, s1, n0, n1, c0, c1 = -56, -37.4, -6.1, 9.8, -13.4, -17.2     # the two wings (along), the arcade (out)
    w0, w1, f = -35, -22.2, 0
    ms, mn = (s0 + s1) / 2, (n0 + n1) / 2
    p = [
        h.part(s.ring([(s0, f), (s0 - .2, c1), (s0 + 2.5, w0), (s1, w0), (s1, c0), (n0, c0), (n0, w1), (n1, w1), (n1, f)]), 0, e),
        # the gallery over the arcade
        h.part(s.box(s1, n0, c1, c0), up, e),
        plane(h, s, e, [(s1, c1 - .6), (n0, c1 - .6), (n0, c0), (s1, c0)], (s1, c1 - .6), (n0, c1 - .6), e, .2),
    ]
    x = [s1 + .3 + i * (n0 - s1 - .6) / 8 for i in range(9)]
    for a in x:
        p.append(h.part(s.box(a - .45, a + .45, c1, c1 + .8), 0, up))
    F0, F1 = (s0 - v, f + v), (n1 + v, f + v)
    R0, R1 = (ms, rz), (mn, rz)
    p += [
        # front range
        plane(h, s, e, [F0, F1, R1, R0], F0, F1, e, k),
        plane(h, s, e, [R0, R1, (n0, c0), (s1, c0)], (s1, c0), (n0, c0), e + 9 * k - (rz - c0) * .27, .27),
        # south wing, hipped at its end
        plane(h, s, e, [F0, R0, (ms + 1, w0 + 8), (s0 + 2, w0 - v)], F0, (s0 + 2, w0 - v), e, .267),
        plane(h, s, e, [R0, (s1 + .6, c0), (s1 + .6, w0 - v), (ms + 1, w0 + 8)], (s1 + .6, c0), (s1 + .6, w0 - v), e, .273),
        plane(h, s, e, [(s0 + 2, w0 - v), (s1 + .6, w0 - v), (ms + 1, w0 + 8)], (s0 + 2, w0 - v), (s1 + .6, w0 - v), e, .303),
        # north wing, its end a gable
        plane(h, s, e, [F1, R1, (mn, w1 - .6), (n1 + v, w1 - .6)], F1, (n1 + v, w1 - .6), e, .305),
        plane(h, s, e, [R1, (n0 - .6, c0), (n0 - .6, w1 - .6), (mn, w1 - .6)], (n0 - .6, c0), (n0 - .6, w1 - .6), e, .316),
    ]
    o = [(s0, f), (s0 - .2, c1), (s0 + 2.5, w0), (s1, w0), (s1, c1), (n0, c1), (n0, w1), (n1, w1), (n1, f)]
    return {'o': [s.ring(o)], 'p': p, 'v': 262, 'g': [
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#####.#####',
        '#####.#####']}
