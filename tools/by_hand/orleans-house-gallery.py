"""Orleans House Gallery, Twickenham: the Octagon Room by James Gibbs, 1720 (the gallery's own page), its west wing, a new
north wing by Kaner Olette Architects (reopened 2018, Donald Insall Associates' page), and the stables and coach house to
the north, converted by Patel Taylor.

A tall eight-sided brick room with a cornice and parapet; a long two-storey wing runs west from it, a slate-roofed block
north. Across a yard the stables make an L of pitched ranges, closed by two flat-roofed rooms under one glass canopy.

Measured: the outlines (OpenStreetMap ways 631392405, 6, 8, 11, 14, 16) and all roof levels (Environment Agency 1 m
lidar, above the yard; the lidar lies about 2 m west and 2 m south of the outlines, which are kept). Estimated from
photographs: the octagon's plinth, band and cornice, the eaves, the canopy. Seen: the octagon from the east, south and north-east, the north wing from
three sides, the stables' yard front, and the architects' axonometric of the whole group. The urns are left out.

`along` runs bearing 60, towards the entrance drive; `out` runs towards the river.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(60, 51.44732, -.31915)
    part, box = h.part, s.box
    C = (9.6, .7)
    p = []

    def roof(a0, a1, o0, o1, base, top, rise, shape):
        p.append([[box(a0, a1, o0, o1)], base, top, rise, shape, None, 0])

    def octagon(apothem):
        r = apothem / cos(pi / 8)
        return s.ring([(C[0] + r * cos(pi * (i + .5) / 4), C[1] + r * sin(pi * (i + .5) / 4)) for i in range(8)])
    p += [part(octagon(5.0), 0, 1.2), part(octagon(4.7), 1.2, 9.4), part(octagon(4.95), 9.4, 10),
          part(octagon(4.7), 10, 10.6), part(octagon(5.35), 10.6, 11.1), part(octagon(4.4), 11.1, 11.4)]
    p.append([[octagon(4.7), octagon(4.35)], 11.1, 12.4, 0, '', None, 0])
    # Steps to the garden door.
    for i in range(3):
        p.append(part(box(14, 15.9 - .5 * i, -.7, 2.1), .35 * i, .35 * (i + 1)))
    # West wing, the older piece in the corner, the link, and the north wing with its slates rising to a flat top.
    p.append(part(box(-23.7, 5.2, -1.5, 4), 0, 6.4))
    roof(-23.7, 5.2, -1.5, 4, 6.4, 7.2, .8, 'gabled')
    p.append(part(box(0, 5.2, -5.4, -1.5), 0, 6.5))
    p.append(part(box(3.6, 9.4, -6, -2.5), 0, 8.6))
    p.append([[s.ring([(-.8, -18.9), (9.6, -19.4), (10.7, -5), (-.1, -5)])], 0, 9.1, 2.2, 'mansard', None, 0])
    # The stables: two pitched ranges round the yard, two flat rooms, the canopy between them.
    roof(-20.4, -12.7, -68.7, -44.6, 0, 5.4, 1.4, 'gabled')
    roof(-20.4, 8.6, -72, -65.4, 0, 5.4, 1.4, 'gabled')
    p.append(part(box(-21.3, -8.2, -45, -38.2), 0, 4))
    p.append(part(box(-5, 8, -45.3, -39), 0, 4))
    p.append(part(box(-12.7, 8, -47.3, -45), 3, 3.2))
    for a in (-8.4, -4.9, 7.7):
        p.append(part(s.circle(a, -47, .14, 8), 0, 3))
    outline = s.ring([(-23.7, 4.2), (4.9, 4), (7.8, 5.5), (12, 5.4), (14.4, 2.6), (14.4, -1.3), (11.5, -4.1), (10.7, -5),
                      (9.6, -19.4), (-.8, -18.9), (0, -1.6), (-23.8, -1.2)])
    yard = s.ring([(-20.4, -45), (-20.4, -72), (8.6, -72), (8.6, -65.4), (-12.7, -65.4), (-12.7, -47.3), (8, -47.3),
                   (8, -39), (-5, -39), (-5, -45), (-8.2, -45), (-8.2, -38.2), (-21.3, -38.2), (-21.3, -45)])
    # The octagon, its round and arched windows, between the two wings.
    mark = ['..#######..',
            '.#########.',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########']
    # From the garden, to the east-south-east.
    return {'o': [outline, yard], 'p': p, 'v': 285, 'g': mark}
