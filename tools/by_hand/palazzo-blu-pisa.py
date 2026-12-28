"""Palazzo Blu (Palazzo Giuli Rosselmini Gualandi), Lungarno Gambacorti 9, Pisa: the blue palace on the Arno, a plain block of three storeys under a
low tiled roof with deep eaves, two short wings on the court behind, and a small walled roof terrace rising from the middle.

Measured, from Tuscany's open data: the walls (building survey of 2010, front 20.5 m) and the roofs (2021 1 m surface model), counted from the street at
the front, 5.6 m above the sea: eaves 20.3 (the survey gives 20.4), highest point of the tiles 23.6, back range 21 to 22.4.
The roof terrace is placed from the 2016 and 2022 aerials, which lean opposite ways and agree within 0.6 m; its height, about 26 at the tall end wall, is
from a photograph across the river and its shadow, good to about 1 m. Roof planes are simplified.
Photographs seen: the front straight on, from both ends and from across the river; the back only from the air.
Not drawn: the lower house on the left (Palazzo Casarosa), which the museum also uses: no source shows its limits.

`along` runs east (bearing 98.5) with the front, `out` south to the court; the front faces the river, on the side of minus `out`.
"""


def draw(h):
    s = h.site(98.5, 43.71559, 10.39976)
    r, b, part = s.ring, s.box, h.part
    E = 20.3

    def lean(ring, high, low, falls):
        q = h.part(s.ring(ring), low, high, high - low, 'skillion')
        q[5] = falls
        return q
    A, B, P, Q = (-13.5, -14.2), (9.5, -13.8), (-6.5, -1), (-6.5, 3)
    walls = [(-12.2, -13), (8.3, -12.5), (7.8, -2.7), (3.8, -2.3), (3.7, 5.4), (10.3, 6.3), (9.2, 15.7), (6.9, 15.1), (7.2, 12.6), (2, 11.7), (-7.9, 11), (-8.3, 14.7), (-12.1, 14.2)]
    p = [part(r(walls), 0, E),
         lean([A, B, P], 23.6, E, 8.5), lean([A, P, Q, (-13.5, 3)], 23.6, E, 278.5),
         lean([B, (9.1, -2.4), (3.9, -2), (3.8, 3), Q, P], 23.6, E, 98.5),
         part(r([(-12.2, 3), (3.8, 3), (3.7, 5.4), (2, 11.7), (-7.9, 11), (-12.1, 11)]), 20, 21),
         lean([(-13, 3), (3.8, 3), (3.8, 12.4), (-13, 12.4)], 22.4, 21, 188.5),
         part(r([(3.7, 5.4), (10.3, 6.3), (9.2, 15.7), (6.9, 15.1), (7.2, 12.6), (3.8, 12)]), E, 21.8),
         part(b(-12.1, -8.1, 11, 14.5), 20, 20.8),
         # roof terrace, its end wall higher
         part(b(-10, -4.8, -2.3, 3.4), 21, 24.8), part(b(-5.8, -4.8, -2.3, 3.4), 24.8, 26)]
    return {'o': [r(walls)], 'p': p, 'v': 200,
            'g': ['......##...',
                  '###########',
                  '.#########.',
                  '.#.#.#.#.#.',
                  '.#########.',
                  '.#.#.#.#.#.',
                  '.#.#.#.#.#.',
                  '.#########.',
                  '.####.####.',
                  '.#.##.##.#.',
                  '.####.####.']}
