"""Toyohashi City Museum of Art and History (opened 1979, refitted 2022 to 2024): a long brick wall with a rounded corner
carried on white columns, the sloping roof of the lobby rising behind it and brick halls stepping back to the north.

Outline from OpenStreetMap, which fits the aerial picture of Japan's mapping agency to about a metre; roofs from that
picture; the floor plans from the museum's own leaflet for the reopening; the front from photographs taken square on and
from the south-west (the museum's site, Walker Plus, Aichi tourist office, museum.or.jp).
Measured: the city's 3D model (Project PLATEAU) gives 13.2 m for the highest point and 9.8 m for the usual roof.
Estimated from the photographs: the halls behind the front 12.3 m, the undercroft 3.5 m, the terrace 0.9 m.
Estimated from shadows: the store, the north-east wing and the east wing, 8 to 8.6 m. The back was seen only from above.
The architect was not found in a source. `along` runs east (91 degrees), `out` runs south.
"""
import math


def draw(h):
    s = h.site(91, 34.7692, 137.395)
    b = lambda a0, a1, o0, o1, z0, z1: h.part(s.box(a0, a1, o0, o1), z0, z1)

    def round_corner(a, o, r=2.5, n=6):
        """The south-west corner at (a, o), rounded, from the west side to the south."""
        return [(a + r - r * math.cos(math.pi / 2 * i / n), o - r + r * math.sin(math.pi / 2 * i / n)) for i in range(n + 1)]

    lobby = h.part(s.box(-39.5, -17, -1, 19.5), 10.4, 13.2, 2.4, 'skillion')
    lobby[5] = 91
    p = [
        # The front: the brick upper floor over an open undercroft, its terrace and round steps.
        h.part(s.ring(round_corner(-51.1, 25.2) + [(-15.5, 25.2), (-15.5, 20.5), (-43.6, 20.5), (-43.6, 9), (-49.7, 9)]), 3.5, 9.8),
        b(-49.5, -15.5, 9, 21, 0, 3.5),
        b(-51.1, -15.5, 20.5, 26.5, 0, .9),
        h.part(s.ring([(-36, 26.5), (-34, 28), (-29, 29.3), (-23, 29.3), (-18, 28), (-16, 26.5)]), 0, .45),
        b(-27.2, -21.5, 25.2, 27.4, 3.5, 4.3),
        # The halls behind it, the higher of the two with the lobby's sloping roof let into its corner.
        h.part(s.ring([(-43.6, -15.2), (-3.1, -15.2), (-3.1, 21.5)] + round_corner(-15.5, 21.5)[::-1] + [(-15.5, -1), (-43.6, -1)]), 0, 12.3),
        b(-43.6, -15.5, -1, 20.5, 0, 10.4),
        lobby,
        b(-42.8, -3.1, -45, -15.2, 0, 12.3),
        b(-32, -13, -34.5, -15.5, 12.3, 13.2),
        # The store, the north-east wing and the east wing.
        b(-33.6, 0, -58.6, -45, 0, 8),
        b(-3.1, 15.2, -53.2, -16.7, 0, 8.6),
        b(-3.1, 8.8, -16.7, 14, 0, 8.4),
    ]
    p += [h.part(s.circle(-49.6 + 5.7 * i, 24, .45, 12), .9, 3.5) for i in range(7)]
    o = s.ring([(1.8, -58.7), (1.8, -53.2), (15.2, -53.2), (15.3, -16.7), (8.8, -16.7), (8.9, 14), (-3.1, 14.1), (-3.1, 21.5), (-15.5, 21.5), (-15.5, 25.2),
                (-51.1, 25.2), (-49.7, 9), (-43.6, 9), (-43.7, -15.4), (-42.8, -15.4), (-42.8, -45), (-33.6, -45), (-33.6, -58.6)])
    mark = ['...#.......',
            '...####....',
            '...######..',
            '.##########',
            '###########',
            '###########',
            '###########',
            '#..#..#..#.',
            '#..#..#..#.',
            '###########']
    return {'o': [o], 'p': p, 'v': 20, 'g': mark}
