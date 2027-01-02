"""Takasaki Museum of Art, on a street corner west of the railway station: a concrete tower with a rounded corner, a wall of
glass beside it, a second concrete wing under a barrel roof, and plain white rooms behind.

Plan: OpenStreetMap's outline, which fits the older rooms in the aerial pictures of Japan's mapping agency and of Esri; the
rooms behind are 2.5 m deeper there than on the map, and are drawn so. No open height survey covers the city. Heights are
solved from three photographs together against the plan (museum.or.jp, nagacumatz.livedoor.blog, travel.ava-intel.com), good
to about 1 m: tower 24.7 m, second wing 24.4 m and its barrel 26 m, glass front 14.5 m, rooms behind 21.5 m. The same
solution gives the entrance doors 2.1 m. The stair house on the back roof (23.3 m) and the glass pyramid on the front roof
(17.4 m) are scaled from one photograph. The small house in the garden is a separate building and is left out.
`along` runs east, `out` runs south; the street front faces east.
"""
import math


def draw(h):
    s = h.site(90, 36.320722, 139.010611)
    bend = [(-1.6 + 7.1 * math.cos(math.radians(d)), 10 + 7.1 * math.sin(math.radians(d))) for d in range(0, 91, 9)]
    tower = [(-3.25, 5.4), (4.5, 4.6)] + bend
    wing = [(.9, -15.4), (2.6, -6.7), (-14.6, -5), (-16.3, -13.7)]
    back = [(-28.9, -15.3), (-16.4, -16), (-16.3, -13.7), (-14.6, -5), (-2.6, -6.2), (-2, 5.3), (-3.25, 5.4), (-4.2, -2.3), (-11, -1.5), (-11, -.9), (-27.6, .1)]
    p = [
        h.part(s.ring(tower), 0, 24.7),
        h.part(s.ring(wing), 0, 24.4),
        h.part(s.ring(wing), 24.4, 26, 1.6, 'round'),
        # The glass front, with the pyramid on its roof.
        h.part(s.ring([(2.6, -6.7), (4.5, 4.6), (-2, 5.3), (-2.6, -6.2)]), 0, 14.5),
        h.part(s.ring([(-1.4, -3.4), (2.1, -3.8), (2.6, -.2), (-.9, .2)]), 14.5, 17.4, 2.9, 'pyramidal'),
        # The rooms behind, and the stair house on their roof.
        h.part(s.ring(back), 0, 21.5),
        h.part(s.box(-23, -15.5, -8.5, -2.5), 21.5, 23.3),
    ]
    outer = [(-28.9, -15.3), (-16.4, -16), (-16.3, -13.7), (.9, -15.4), (2.6, -6.7), (4.5, 4.6)] + bend + [(-3.25, 5.4), (-4.2, -2.3), (-11, -1.5), (-11, -.9), (-27.6, .1)]
    mark = ['........##.',
            '.####..####',
            '#####..####',
            '#####..####',
            '#####..####',
            '###########',
            '#####.#.###',
            '######.####',
            '#####.#.###',
            '#.#########',
            '#.#########']
    return {'o': [s.ring(outer)], 'p': p, 'v': 300, 'g': mark}
