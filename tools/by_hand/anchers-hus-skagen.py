"""Anchers Hus, Skagen: the red house of the painters Anna and Michael Ancher. A long low house on the street side, a middle wing behind
it, and the tall studio wing at the back, all under red tiled roofs with clipped gables; flat additions fill the north-east corner.

Measured: the plan, from OpenStreetMap's outline (way 211716002) and Esri's aerial at zoom 20. The heights, from four photographs (the
street front, the studio's west gable, the garden side and one from a drone) whose cameras were solved together against that plan, with
a few pixels left over: studio ridge 9.0 m, middle ridge 7.2, front ridge 5.6, eaves about 2.4, front door 2 m as a check.
The flat additions (2.8 and 3.4 m) and the studio's north eave come from the length of their shadows beside the others'.
Estimated: the height of the studio's north dormer, which only the aerial shows, the flat link behind the front house and the
exact bend of the roofs near their eaves. The chimneys and the studio's door case are left out.

`along` runs with the street front, to the east-north-east (bearing 65.4); `out` runs towards the front, from the record's pin.
"""
from math import atan2, degrees, sin, cos, radians


def draw(h):
    s = h.site(65.4, 57.72613, 10.59691)
    p = []

    def flat(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top))

    base = 0

    def plane(low, high, a, b, *rest):
        """A solid under a roof slope: `low` along a-b, rising to `high` at the farthest of the other corners."""
        q = h.part(s.ring([a, b] + list(rest)), base, high, round(high - low, 2), 'skillion')
        n = (b[1] - a[1], a[0] - b[0])
        if n[0] * (rest[0][0] - a[0]) + n[1] * (rest[0][1] - a[1]) > 0:
            n = (-n[0], -n[1])
        t = radians(65.4)
        q[5] = round(degrees(atan2(n[0] * sin(t) + n[1] * cos(t), n[0] * cos(t) - n[1] * sin(t))) % 360, 1)
        p.append(q)

    # The studio: ridge along the wing, gables clipped at both ends, the south slope running down over the step in the plan.
    W, E, R, r = -8.2, 1.2, 9.0, -6.9
    p.append(h.part(s.ring([(W, -12.4), (E, -12.4), (E, -.5), (-6.8, -.5), (-6.8, -3.3), (W, -3.3)]), 0, 2.4))
    base = 2.4
    plane(2.4, R, (-6.8, -.5), (E, -.5), (E, -4.95), (E - 1.1, r), (-7.1, r), (-6.8, -6.5))
    plane(5.3, R, (W, -3.3), (-6.8, -3.3), (-6.8, r), (-7.1, r), (W, -4.95))
    plane(5.5, R, (W, -10.2), (E, -10.2), (E, -8.85), (E - 1.1, r), (-7.1, r), (W, -8.85))
    plane(4.7, 5.5, (W, -12.4), (E, -12.4), (E, -10.2), (W, -10.2))
    plane(6.9, R, (W, -8.85), (W, -4.95), (-7.1, r))
    plane(6.9, R, (E, -8.85), (E, -4.95), (E - 1.1, r))
    # its dormer to the north
    plane(5.7, 6.6, (-3.8, -11.8), (-3.8, -9.0), (-2.75, -9.0), (-2.75, -11.8))
    plane(5.7, 6.6, (-1.7, -11.8), (-1.7, -9.0), (-2.75, -9.0), (-2.75, -11.8))
    # The middle wing.
    M, m = 7.2, .65
    flat(-3.5, 4.8, -4, 7.6, 2.5)
    base = 2.5
    plane(2.5, M, (-3.5, -.5), (-3.5, 7.6), (-.75, 7.6), (m, 6.5), (m, -4.6), (-.5, -4.6))
    plane(2.5, M, (4.8, -4), (4.8, 7.6), (2.05, 7.6), (m, 6.5), (m, -4))
    plane(5.2, M, (-.75, 7.6), (2.05, 7.6), (m, 6.5))
    plane(5.0, 5.7, (-2.9, 3.4), (-.9, 3.4), (-.9, 4.25), (-2.9, 4.25))
    plane(5.0, 5.7, (-2.9, 5.1), (-.9, 5.1), (-.9, 4.25), (-2.9, 4.25))
    # The front house: clipped gables; its back slope runs lower over the western half.
    A, B, F, f = -12.7, 7.0, 5.65, 12.1
    p.append(h.part(s.ring([(A, 14.8), (A, 6.5), (-3.5, 6.5), (-3.5, 9.5), (B, 9.5), (B, 14.8)]), 0, 2.4))
    base = 2.4
    plane(2.4, F, (A, 14.8), (B, 14.8), (B, 13.2), (B - 1.5, f), (A + 1.8, f), (A, 13.2))
    plane(3.5, F, (A, 9.5), (B, 9.5), (B, 10.8), (B - 1.5, f), (A + 1.8, f), (A, 10.8))
    plane(4.5, F, (A, 10.8), (A, 13.2), (A + 1.8, f))
    plane(4.5, F, (B, 10.8), (B, 13.2), (B - 1.5, f))
    plane(2.4, 3.5, (A, 6.5), (-3.5, 6.5), (-3.5, 9.5), (A, 9.5))
    flat(-3.5, 4.8, 7.6, 9.5, 2.6)
    flat(4.8, B, 8.3, 9.5, 2.6)
    # Flat additions in the north-east corner.
    flat(E, 5.2, -12.6, -4, 3.4)
    flat(5.2, 9.3, -12.6, -6.6, 2.8)
    o = [(7.0, 14.8), (-12.7, 14.8), (-12.7, 6.5), (-3.5, 6.5), (-3.5, -.5), (-6.8, -.5), (-6.8, -3.3), (-8.2, -3.3), (-8.2, -12.6),
         (9.3, -12.6), (9.3, -6.6), (4.8, -6.6), (4.8, 8.3), (7.0, 8.3)]
    mark = ['...###.....',
            '..#####....',
            '.#######...',
            '##.....####',
            '##.#.#.####',
            '##.#.#.####',
            '###########',
            '#.....#.#.#',
            '#.###.#####',
            '#.#.#.#.#.#',
            '#.#.#.#####']
    # From the garden in the west: the studio's gable, the middle wing, the end of the front house.
    return {'o': [s.ring(o)], 'p': p, 'v': 50, 'g': mark}
