"""Vendsyssel Kunstmuseum, Hjoerring: Bechs Klaedefabrik, a brick cloth mill of 1894, made into the museum in 2001-03 by C.F. Moeller's
office (realdania.dk). A long wing of two tall floors with arched windows, a broad gabled house and a second wing at its south end, an
open steel stair tower at the entrance, and in the yard the glazed wedge over the stairs to the underground extension of 2009.

Measured: the plan, from OpenStreetMap's outline (way 410667143) and Esri's aerial at zoom 20 (its lean to the north allowed for). The
heights, from five photographs (the entrance twice, the east side, the yard twice) whose cameras were solved together against that plan:
stair tower 11.1 m, eaves of the long wing 8.9 and ridge 12.0, the gable behind the tower 12.1 (all about 0.3 m), the wedge 3.7. The
low wing in the yard (3.7 at its eave), the glazed box over it (6) and the lift housing on the roof (11.6) are read on the same
yard photographs. The eaves and ridge of the house on the square follow from how far they lean in the aerial (about 1 m).
Estimated: the two low sheds to the west (3 m), which OpenStreetMap maps as part of the museum. Skylights and stairs are left out.

`along` runs east (bearing 82.3), `out` runs south, square to the long wing, from the record's pin.
"""
from math import atan2, cos, degrees, radians, sin


def draw(h):
    s = h.site(82.3, 57.46098, 9.9872)
    p = []

    def wall(pts, top):
        p.append(h.part(s.ring(pts), 0, top))

    def box(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top))

    def plane(low, high, a, b, *rest):
        """A roof slope: `low` along a-b, rising to `high` at the farthest of the other corners."""
        q = h.part(s.ring([a, b] + list(rest)), low, high, round(high - low, 2), 'skillion')
        n = (b[1] - a[1], a[0] - b[0])
        if n[0] * (rest[0][0] - a[0]) + n[1] * (rest[0][1] - a[1]) > 0:
            n = (-n[0], -n[1])
        t = radians(82.3)
        q[5] = round(degrees(atan2(n[0] * sin(t) + n[1] * cos(t), n[0] * cos(t) - n[1] * sin(t))) % 360, 1)
        p.append(q)

    # the long wing
    W, E, N, m = 1.2, 12.8, -27.0, 7.0
    box(W, E, N, 17.4, 8.9)
    plane(8.9, 12.0, (W, N), (W, 17.4), (m, 21), (m, N))
    plane(8.9, 12.0, (E, N), (E, 17.4), (m, 21), (m, N))
    # the wing across its south end, with a gable to the entrance
    R = 12.1
    wall([(-12.5, 15.5), (E, 15.5), (E, 25.4), (-12.5, 25.4)], 7.4)
    plane(7.4, R, (-12.5, 15.5), (E, 15.5), (E, 21.3), (-12.5, 21.3))
    plane(8.5, R, (-12.5, 25.4), (E, 25.4), (E, 21.3), (-12.5, 21.3))
    p.append(h.part(s.box(-12.5, E, 21.3, 25.4), 7.4, 8.5))
    # the house on the square
    wall([(1.5, 21.3), (E, 21.3), (E, 25.6), (15.9, 25.6), (15.9, 35.5), (12.5, 35.2), (1.5, 33.8)], 8.9)
    plane(8.9, 12.0, (1.5, 21.3), (1.5, 33.8), (8.7, 34.7), (8.7, 21.3))
    plane(8.9, 12.0, (15.9, 35.5), (15.9, 25.6), (E, 25.6), (E, 21.3), (8.7, 21.3), (8.7, 34.7))
    # the lift housing, the low wing in the yard with the glazed box over it
    box(-1.2, 1.7, 15.5, 19.2, 11.6)
    wall([(-14.6, 4.2), (W, 4.2), (W, 12.4), (-14.0, 12.4)], 3.7)
    plane(3.7, 4.9, (-14.6, 4.2), (W, 4.2), (W, 8.1), (-14.3, 8.1))
    plane(3.7, 4.9, (-14.0, 12.4), (W, 12.4), (W, 8.1), (-14.3, 8.1))
    box(-10.0, W, 11.0, 15.5, 6.0)
    # the open stair tower
    box(12.8, 15.5, 16.2, 25.6, 11.1)
    # the wedge: a roof that rises to the south, and its glass side
    plane(0, 3.7, (-5.65, -19.8), (-5.55, -19.8), (-.5, -7.4), (-5.6, -7.4))
    plane(0, 3.7, (-5.6, -19.8), (-9.1, -9.0), (-5.6, -7.4))
    # low sheds
    wall([(-27.1, -14.9), (-27.1, -21.7), (-17.1, -21.9), (-18.0, -14.7)], 3.0)
    wall([(-14.0, 2.5), (-23.6, 4.0), (-25.4, -3.9), (-20.8, -4.6), (-21.0, -6.0), (-17.1, -6.9)], 3.0)
    o = [[(W, N), (E, N), (E, 16.2), (15.5, 16.2), (15.5, 25.6), (15.9, 25.6), (15.9, 35.5), (12.5, 35.2), (1.5, 33.8), (1.5, 25.4),
          (-12.5, 25.4), (-12.5, 15.5), (-10, 15.5), (-10, 12.4), (-14.0, 12.4), (-14.6, 4.2), (W, 4.2)]]
    mark = ['.##........',
            '####.......',
            '#######....',
            '#.#.#######',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the square in the south-east, looking north-west at the stair tower and the long wing.
    return {'o': [s.ring(r) for r in o], 'p': p, 'v': 305, 'g': mark}
