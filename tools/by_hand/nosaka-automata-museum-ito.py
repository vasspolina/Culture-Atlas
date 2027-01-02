"""Nosaka Automata Museum, Ito: a long pale hall with a strip of windows under a thin, low, overhanging roof, and a lower
brick wing with the cafe at its south end.

Measured: the tallest point, 175.5 m above the sea in Japan's PLATEAU city model (11.5 m above the model's lowest ground,
164.0 m); the lawn at the door lies at 166.4 m (mapping agency, 1 m laser heights), so the ridge stands 9.1 m above the front.
The plan is read from three dated aerial pictures of the same agency, allowing for the lean of the roofs; OpenStreetMap
and PLATEAU draw it roughly and 2 to 4 m apart, so the place is good to about 2 m.
Scaled from photographs of the front (izumilu.com, freelife.ne.jp, museum.or.jp) against a door opening taken as 2.7 m: the eaves
7.9 m, which fits the low slope of the roof, the brick walls 5.5 m, the cafe roof 2.8 to 3.9 m. The back is known only
from above. The concrete slab over the door is left out.
`along` runs south-south-west (194 degrees), `out` runs west-north-west to the lawn and the avenue.
"""


def draw(h):
    s = h.site(194, 34.889444, 139.104306)
    hall = [(-20.3, 3.3), (2.6, 3.3), (2.6, -4.7), (-12.3, -4.7), (-12.3, -9.2), (-20.3, -9.2)]
    wing = [(2.6, -5.5), (7, -8), (12, -1), (12, 4.5), (10.5, 9.5), (5, 11.5), (2.6, 4.5)]
    p = [
        h.part(s.ring(hall), 0, 7.7),
        # The roof: two low hipped roofs that meet in an L, eaves .8 m past the walls.
        h.part(s.box(-21.1, 3.4, -5.5, 4.1), 7.7, 9.1, 1.2, 'hipped'),
        h.part(s.box(-21.1, -11.5, -10, 4.1), 7.7, 9.1, 1.2, 'hipped'),
        # The brick wing and the low cafe in front of it.
        h.part(s.ring(wing), 0, 5.5),
        h.part(s.ring([(-.6, 3.3), (2.6, 3.3), (2.6, 4.5), (5, 11.5), (2.4, 8)]), 0, 2.8),
        s.slope([(-.9, 3.3), (2.1, 8.4)], [(2.6, 3.3), (4.2, 9.1)], 2.8, 3.9),
    ]
    p[-1][1], p[-1][3] = 2.7, 1.1
    outer = [(-20.3, 3.3), (-.6, 3.3), (2.4, 8), (5, 11.5), (10.5, 9.5), (12, 4.5), (12, -1), (7, -8), (2.6, -5.5), (2.6, -4.7), (-12.3, -4.7), (-12.3, -9.2), (-20.3, -9.2)]
    mark = ['#########..',
            '.#.#.#.#...',
            '########...',
            '###########',
            '####..#####',
            '####..##.#.',
            '####..#####']
    return {'o': [s.ring(outer)], 'p': p, 'v': 120, 'g': mark}
