"""Herregaarden Odden, Mygdal: a white manor house with red tiled roofs, home of Victor Petersen's J.F. Willumsen collection.
Two tall wings meet in a corner; a low wing with its gable to the front stands at the north-west, and a low piece ends the south-east wing.

Measured: the plan, from OpenStreetMap's outline (way 233510525). The heights, from two photographs (the front from the south-west and
the side from the south-east) whose cameras were solved together against that plan, with 1 to 4 pixels left over: above the top of the
black base the tall eaves stand 7.4 m and the ridge 12.4, the low wing's eaves 3.4 and ridge 6.6, the low end piece's eaves 2.6.
The place where the tall south-east wing stops comes from the same two photographs (about 1.5 m).
Seen on a photograph from the fields to the north-east: the far ends of all three wings are plain gables.
Estimated: the ridge of the low end piece (5.8 m, read once), the shed at its far end, and the level of the ground, taken as 0.6 m
under the top of the black base (it falls from about 0.2 at the door to 1 m at the corner). The small lean-to and wall between the
wings at the back and the chimneys are left out.

`along` runs east, `out` runs south (bearing 90), from the record's pin in the court.
"""
from math import atan2, degrees, hypot


def draw(h):
    s = h.site(90, 57.53778, 10.09404)
    p = []

    def wall(pts, top):
        p.append(h.part(s.ring(pts), 0, top))

    def plane(a, b, rest, low, high):
        """A roof slope: level at `low` along a-b, rising to `high` at the corners in `rest`."""
        q = h.part(s.ring([a, b] + rest), low, high, round(high - low, 2), 'skillion')
        n = (b[1] - a[1], a[0] - b[0])
        if n[0] * (rest[0][0] - a[0]) + n[1] * (rest[0][1] - a[1]) > 0:
            n = (-n[0], -n[1])
        q[5] = round(degrees(atan2(n[0], -n[1])) % 360, 1)
        p.append(q)

    def house(a, b, c, d, eave, ridge):
        """A gabled house whose long sides are a-b and d-c."""
        wall([a, b, c, d], eave)
        m, n = [((x[0] + y[0]) / 2, (x[1] + y[1]) / 2) for x, y in ((a, d), (b, c))]
        plane(a, b, [n, m], eave, ridge)
        plane(d, c, [n, m], eave, ridge)

    E, R = 8.0, 13.0
    # the front wing (its front bends slightly near the corner) and the tall part of the south-east wing, one roof round the corner
    w, bend, corner, wi, ci = (-13.9, -.4), (6.5, 13.1), (13.6, 16.5), (-9.1, -7.7), (10.2, 5.2)
    e, ei = (23.6, -4.4), (16.4, -7.8)
    r0, rb, r1, r2 = (-11.5, -4.05), (8.9, 9.1), (11.9, 10.9), (20.0, -6.1)
    wall([w, bend, corner, e, ei, ci, wi], E)
    plane(w, bend, [rb, r0], E, R)
    plane(bend, corner, [r1, rb], E, R)
    plane(wi, ci, [r1, r0], E, R)
    plane(corner, e, [r2, r1], E, R)
    plane(ci, ei, [r2, r1], E, R)
    # the low wing at the north-west
    house((-20.9, -6.3), (-7.8, -26.0), (-1.8, -22.0), (-13.3, -3.6), 4.0, 7.2)
    # the low end of the south-east wing and the shed on it
    house((23.6, -4.4), (27.8, -13.3), (20.6, -16.7), (16.4, -7.8), 3.2, 6.4)
    wall([(24.8, -14.7), (27.4, -13.5), (28.3, -15.3), (25.7, -16.6)], 2.4)
    o = [(-20.9, -6.3), (-7.8, -26.0), (-1.8, -22.0), (-11.1, -7.9), (-9.6, -6.9), (-9.1, -7.7), (10.2, 5.2), (20.6, -16.7), (24.8, -14.7),
         (25.7, -16.6), (28.3, -15.3), (27.4, -13.5), (27.8, -13.3), (13.6, 16.5), (6.5, 13.1), (-13.9, -.4), (-13.3, -1.3)]
    mark = ['...........',
            '...#######.',
            '..########.',
            '..#########',
            '.#.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '.#.#.#.#.##',
            '##.#...#.##',
            '#####.#####']
    # From the drive in the south, looking north at the front and the side.
    return {'o': [s.ring(o)], 'p': p, 'v': 5, 'g': mark}
