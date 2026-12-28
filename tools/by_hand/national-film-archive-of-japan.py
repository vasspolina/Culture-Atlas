"""National Film Archive of Japan, Kyobashi, Tokyo: a granite-faced street block with a glazed triangle standing in the top of its
front, over a two-storey glass base and a square stone portal.

Outline and roof heights are the city's 3D model's (Project PLATEAU, where the building is named): roof 30.9 m, parapet 31.4 m,
two plant rooms 34.6 m. The front is measured off a square-on photograph by the width of the building: the triangle (10.7 m wide,
from 28 m to about 36.5 m), the glass base (10.6 m high) and the portal (8.6 m wide, 6.2 m high). How far these three stand
out from the wall is estimated.
`along` runs east-south-east (115 degrees) with the front, `out` south-south-west, away from the main street.
"""


def draw(h):
    s = h.site(115, 35.675527, 139.770611)
    o = [(-8.3, -15.3), (12.3, -15.1), (11.8, 19.6), (-3.8, 19.2), (-3.8, 16.4), (-8.8, 16.3)]
    c = 1.9                                               # the middle of the front
    triangle = h.part(s.box(c - 5.35, c + 5.35, -15.9, -14), 28.1, 36.5, 8.1, 'gabled')
    triangle[6] = 1                                       # the ridge runs in from the street
    p = [
        h.part(s.ring(o), 0, 30.9),
        h.part(s.ring([(-8.3, -15.3), (12.3, -15.1), (12.3, -14.6), (-8.3, -14.8)]), 30.9, 31.4),     # parapets
        h.part(s.ring([(11.8, -14.6), (12.3, -14.6), (11.8, 19.6), (11.3, 19.6)]), 30.9, 31.4),
        h.part(s.ring([(-8.3, -14.8), (-7.8, -14.8), (-8.3, 16.3), (-8.8, 16.3)]), 30.9, 31.4),
        h.part(s.ring([(-3.8, 18.7), (11.3, 19.1), (11.3, 19.6), (-3.8, 19.2)]), 30.9, 31.4),
        h.part(s.ring([(-7.8, -12), (-0.1, -11.8), (-0.3, -7), (-2.6, -7.1), (-2.7, -4.6), (-7.8, -4.8)]), 30.9, 34.6),
        h.part(s.ring([(-8, 6.2), (-5.8, 6.3), (-5.8, 9), (5, 9.4), (4.8, 16.5), (2.7, 16.4), (2.8, 13.6), (-0.8, 13.4),
                       (-0.9, 16.3), (-2.7, 16.2), (-2.6, 12.4), (-8, 12.3)]), 30.9, 34.6),
        triangle,
        h.part(s.box(-8.3, 12.3, -15.8, -15), 0, 10.6),                                                # the glass base
        h.part(s.box(c - 4.3, c - 3.2, -17.4, -15.5), 0, 5),                                           # the portal
        h.part(s.box(c + 3.2, c + 4.3, -17.4, -15.5), 0, 5),
        h.part(s.box(c - 4.3, c + 4.3, -17.4, -15.5), 5, 6.2),
    ]
    mark = ['.....#.....',
            '....#.#....',
            '###.....###',
            '###########',
            '#.........#',
            '###.....###',
            '####...####',
            '###########',
            '#.#.....#.#',
            '#.#.....#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 205, 'g': mark}
