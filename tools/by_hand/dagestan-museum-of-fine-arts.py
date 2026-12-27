"""Dagestan Museum of Fine Arts (Patimat Gamzatova), ulitsa Gorkogo 8, Makhachkala: a two-storey house on a high plinth at the
corner of Gorkogo and Daniyalova, with a rounded corner over a porch of two columns.

Sources: OpenStreetMap relation 6865469 (the outline, kept); one photograph of the corner with the museum's name on it
(geomerid.com); Esri World Imagery for the roofs. No photograph of the long side or the back was found.

Measured: the plan. Estimated: every height, from the porch's columns and door in the one photograph (plinth 1.6 m, cornice
9.9 m, parapet 10.9 m), and the roof's rise. The recess of the porch and its columns are placed by eye.

`along` runs north and `out` east from the pin. The rounded corner is an arc about (3.9, 2.6), radius 7.6 m, which fits
the mapped corners to about a metre.
"""
import math


def draw(h):
    s = h.site(0, 42.982348, 47.510768)
    part = h.part

    def pol(d, r):
        return (3.9 + r * math.sin(math.radians(d)), 2.6 + r * math.cos(math.radians(d)))
    back = [(11.9, 5.2), (32.4, -21.9), (18.8, -32.4), (3.1, -12.3), (-1.4, -15.5), (-12.7, -0.5)]
    curve = [pol(-30 + 92 * i / 12, 7.6) for i in range(13)]
    full = s.ring(back + curve)
    ground = s.ring(back + [pol(-30, 7.6), pol(-20, 7.6), pol(-20, 5.0), pol(12, 4.4), pol(44, 5.0), pol(44, 7.6), pol(53, 7.6), pol(62, 7.6)])
    p = [
        part(full, 0, 1.6),
        part(ground, 1.6, 5.3),                               # the porch is cut out of the corner
        part(full, 5.3, 9.9),
        part(s.ring([(32.4, -21.9), (18.8, -32.4), (0.5, -8.4), (14.1, 2.1)]), 9.9, 12.5, 2.6, 'gabled'),
        part(s.ring([(-12.7, -0.5), (-1.4, -15.5), (11.2, -5.9), (-0.1, 9.1)]), 9.9, 12.6, 2.7, 'hipped'),
        part(s.ring([pol(-34 + 100 * i / 12, 7.8) for i in range(13)] + [pol(66 - 100 * i / 12, 7.1) for i in range(13)]), 9.9, 10.9),
        part(s.ring([pol(-6 + 36 * i / 6, 8.4) for i in range(7)] + [pol(30, 7.0), pol(-6, 7.0)]), 0, 1.6),
    ]
    for d in (2, 22):
        a, o = pol(d, 7.7)
        p.append(part(s.circle(a, o, 0.42, 12), 1.6, 5.3))
    return {
        'o': [full],
        'p': p,
        'v': 258,
        'g': [
            '..#######..',
            '.#########.',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
        ],
    }
