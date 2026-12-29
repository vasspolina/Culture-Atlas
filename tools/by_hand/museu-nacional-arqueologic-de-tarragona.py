"""Museu Nacional Arqueologic de Tarragona, Placa del Rei: the museum's building by Josep M. Monrava, municipal
architect (mnat.cat), in use since 1960, reopened in December 2026 after works that also renewed the roof.

A stone block on the town's Roman wall: a long wing with a half-round western end, and across its other end a shorter
block with a rounded corner that carries the entrance, between a corner pier and two columns. A cornice runs round
above the second row of windows; the top storey stands a little back from it, and further back over the entrance,
where there is a terrace.
Measured: the walls (Spanish cadastre) and the roof level, 14.4 m above the square (state surface model). Read off the
state aerial photograph and the photographs of the square: the terrace, the sunk machine deck, the skylight, the
cornice level and the entrance. The road on the sea side lies about 3 m below the square, on which the model stands;
no photograph of that side was found.

`along` runs east-north-east with the long wing and `out` towards the sea, in metres from the pin.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(60, 41.11669, 1.25853)
    part = h.part
    CORN, ROOF, EDGE = 10.9, 14.0, 14.5

    def poly(pts, base, top):
        return part(s.ring(pts), base, top)

    def body(d):
        """The whole plan, drawn in by d metres (the front of the entrance block apart)."""
        r = 5.8 - d
        west = [(-22.6 + r * cos(t), 8.55 + r * sin(t)) for t in [pi / 2 + i * pi / 14 for i in range(15)]]
        q = 3.2 - d
        corner = [(13.7 + q * sin(t), -2.5 - q * cos(t)) for t in [i * pi / 12 for i in range(7)]]
        return west, corner

    def plan(d, front):
        west, corner = body(d)
        return west + [(front, 2.7 + d), (front, -5.7 + d)] + corner + [
            (16.9 - d, 2.5 + d), (22.4 - d, 2.5 + d), (22.4 - d, 14.35 - d)]

    west, corner = body(0)
    # Up to the cornice, with the recess of the entrance left open.
    low = west + [(-1.7, 2.7), (-1.7, -3.7), (-3.05, -3.7), (-3.05, -5.7)] + corner + [
        (16.9, 2.5), (22.4, 2.5), (22.4, 14.35)]
    p = [
        poly(low, 0, 9.4),
        poly(plan(0, -3.05), 9.4, CORN - .5),
        poly(plan(-0.35, -3.4), CORN - .5, CORN),
    ]
    # The top storey round the sunk machine deck, then its edge.
    DECK = (-2.6, 10.2, 5.8, 13.6)
    a0, a1, o0, o1 = DECK
    def top_ring(d, front, z0, z1):
        q = poly(plan(d, front), z0, z1)
        q[0].append(s.box(a0, a1, o0, o1))
        return q
    p.append(top_ring(0.4, 0.6, CORN, ROOF - .4))
    p.append(top_ring(0.0, 0.2, ROOF - .4, ROOF))
    p.append(poly([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], CORN, 12.3))
    # The parapet of the long wing and of the block, a narrow edge.
    edge = poly(plan(0.0, 0.2), ROOF, EDGE)
    edge[0].append(s.ring(plan(0.5, 0.7)))
    p.append(edge)
    p.append(poly([(5.8, -1.6), (9.4, -1.6), (9.4, 4.4), (5.8, 4.4)], ROOF, 14.7))
    # The entrance: two columns in the recess, the landing and its steps.
    for o in (-2.7, 1.7):
        p.append(part(s.circle(-2.4, o, 0.6, 16), 1.5, 9.4))
        p.append(part(s.box(-3.05, -1.7, o - .75, o + .75), 0, 1.5))
    p.append(poly([(-7.0, -2.0), (-3.05, -2.0), (-3.05, 2.7), (-12.0, 2.7), (-12.0, 0.5), (-7.0, 0.5)], 0, 0.6))
    p.append(poly([(-7.8, -2.8), (-3.05, -2.8), (-3.05, -2.0), (-7.0, -2.0), (-7.0, 0.5), (-7.8, 0.5)], 0, 0.3))
    # From the square: the entrance block on the left, the long rows of windows on the right.
    mark = ['...........',
            '..#########',
            '..#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#######',
            '#.#.#######',
            '#.#.#.#.#.#',
            '#.#.#######',
            '###########',
            '...........']
    # From the square, looking east.
    return {'o': [s.ring(plan(0, -3.05))], 'p': p, 'v': 95, 'g': mark}
