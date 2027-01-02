"""Museo della Societa di Esecutori di Pie Disposizioni, Siena: the Society's own house at Via Roma 71 (its name is carved over the door), built
on to the church of the Santuccio, with which it formed a convent. The museum's rooms are behind the arched windows of the ground floor.
Left out: the church (another owner runs it) and the one-storey range beyond the house.

`along` runs south-east with the front on Via Roma, `out` runs square to it, towards the street. Ground = the street.

Plan and eaves (13.1 m): the Region of Tuscany's survey, as carried by EUBUCCO; the door and eaves in a street photograph agree within half a metre.
The roof's shape (a ridge hipped at the south-east end) is from the aerial picture. Estimated: its slope, so the ridge, 3.5 m over the eaves.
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
    s = h.site(153.4, 43.315269, 11.339503)
    wall = [(13.5, -10.5), (35.9, -10.4), (33, -32.8), (15.5, -29.8), (16.8, -22.9), (12.2, -22.3)]
    e, v = 13.1, .7
    f0, f1, b1, b0 = (13.5, -10.5 + v), (35.9 + v, -10.4 + v), (33 + v, -32.8 - v), (15.5, -29.8 - v)
    r0, r1 = (12.2, -21.6), (25, -21.6)
    p = [h.part(s.ring(wall), 0, e),
         plane(h, s, e, [f0, f1, r1, r0], f0, f1, e, .3),
         plane(h, s, e, [f1, b1, r1], f1, b1, e, .322),
         plane(h, s, e, [r0, r1, b1, b0, (16.8, -22.9)], b0, b1, e, .345)]
    return {'o': [s.ring(wall)], 'p': p, 'v': 95, 'g': [
        '...#####...',
        '.#########.',
        '###########',
        '#.#.##.#.##',
        '#.#.##.#.##',
        '###########',
        '###########',
        '#.##.##.###',
        '#.##.##.#.#',
        '#########.#',
        '#########.#']}
