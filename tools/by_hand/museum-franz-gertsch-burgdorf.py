"""Museum Franz Gertsch, Burgdorf (2002, Hansueli Joerg and Martin Sturm): three plain concrete cubes set at right angles on a slope, all to one roof
level, with a public footpath passing under the street one; and the low concrete extension of 2019 (Martin Sturm) in the corner before them, whose
tilted south side is a clock of the seasons.

Measured: plan and every roof height, from swisstopo's lidar surface (2023) less its terrain model, above the pavement at the street corner (534.85 m
above sea): the cubes 10.7 m, the link between two of them 7.4, the extension 2.8, its tilted crest up to 4.1. The ground rises to the south-west, so
the farthest cube really stands only 6.8 m out of it; the model shows it down to the street's level.
OpenStreetMap's outline joins the courts to the building and is not used.
Estimated from photographs: the open corner and passage under the street cube (3 m high) and the recess under the far cube (its floor taken from the
measured forecourt, its depth a guess); the crest of the extension is simplified to two tilted slabs.
Left out: the stepped forecourt, the low walls and the sunken court behind.

`along` runs north-north-east (bearing 28.7), towards Lyssachstrasse, `out` east-south-east, towards Platanenstrasse.
"""
import math

B = 28.7


def draw(h):
    s = h.site(B, 47.05793, 7.625)
    p = []

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o, base=None):
        """A sloping top from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low if base is None else base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # the street cube, open at its corner and along the footpath
    wall(box(15.2, 26, -14.6, 2.5), 3)
    wall(box(15.2, 22.6, 7.4, 8), 3)
    wall(box(25.4, 26, 7.4, 8), 3)
    wall(box(15.2, 26, -14.6, 8), 10.7, 3)
    # the middle cube, with a slot in its side, and the link
    wall([(-1.3, -1.4), (11.8, -1.4), (11.8, 26.3), (-1.3, 26.3), (-1.3, 7.6), (2.9, 7.2), (2.9, 4.4), (-1.3, 4.1)], 10.7)
    wall(box(-8, -1.3, -1.4, 1.3), 7.4)
    # the far cube, cut away at the foot of its corner
    wall(box(-30.4, -8, -11, 4.4), 3.9)
    wall([(-28.4, -11), (-8, -11), (-8, 4.4), (-20, 4.4), (-20, 1.4), (-28.4, 1.4)], 6.7, 3.9)
    wall(box(-30.4, -8, -11, 4.4), 10.7, 6.7)
    # the extension: body, rising side, tilted slabs
    wall([(14.8, 12.6), (26.9, 13.4), (26, 26), (14, 26)], 2.8)
    plane([(25.5, 18), (26.6, 18), (26, 26), (24.9, 26)], 2.8, 3.9, 0, -1)
    plane(box(14, 19, 25.6, 29.6), 2.7, 3.8, 1, 0, 0)
    plane(box(19, 26, 25.6, 30.4), 2.7, 4.1, 1, 0, 0)
    rings = [[(15.2, -14.6), (26, -14.6), (26, 8), (15.2, 8)],
             [(-30.4, -11), (-8, -11), (-8, -1.4), (11.8, -1.4), (11.8, 26.3), (-1.3, 26.3), (-1.3, 7.6), (2.9, 7.2), (2.9, 4.4), (-1.3, 4.1), (-1.3, 1.3),
              (-8, 1.3), (-8, 4.4), (-30.4, 4.4)],
             [(14.8, 12.6), (26.9, 13.4), (26, 26), (26, 30.4), (19, 30.4), (19, 29.6), (14, 29.6), (14, 26)]]
    return {'o': [s.ring(r) for r in rings], 'p': p, 'v': 275,
            'g': ['........###',
                  '#######.###',
                  '#######.#.#',
                  '#######.###',
                  '#######.#.#',
                  '#######.###',
                  '#..#.....##',
                  '####.##..##',
                  '#########..',
                  '#########..']}
