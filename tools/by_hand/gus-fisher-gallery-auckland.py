"""Gus Fisher Gallery, in the Kenneth Myers Centre, 74 Shortland Street, Auckland (1935), built as the studios of radio
station 1YA: a nearly windowless brick block with a parapet all round and a taller entrance in the middle of its front.

Drawn: the block and its parapet, the entrance, the raised studio roofs behind it and the low skylight. Left out: the
brick piers and arcading of the walls, the steps and front wall, and the open steel aerial mast on the roof (about
40 m above the street), which as a solid shape would read as a spire.

Sources: OpenStreetMap way 23907824 ('Kenneth Myers Centre') for the outline; the open 1 m lidar of Auckland (LINZ) for
the heights; photographs on Wikimedia Commons (front, and both front corners). The heights come from the 2016-2018
flight: in the 2024 flight the walls stand under a temporary cover.

Measured (lidar, above Shortland Street at the entrance): parapet 8.7 m, flat roof 7.1, entrance 9.4, raised roofs
10.7. The street rises about 4 m along the front and the ground behind is about 12 m lower; the flat map cannot show it.
Estimated: the entrance's width (7.4 m, from the front photograph) and the parapet's thickness.

`along` runs east-north-east along the front, `out` runs south-south-east toward the street.
"""


def draw(h):
    s = h.site(75, -36.846983, 174.76951)
    P, B = h.part, s.box
    A0, A1, O0, O1 = -22.6, 11.9, -41.7, -16.8
    T = 0.7
    p = [
        P(B(A0, A1, O0, O1), 0, 7.1),
        # the parapet
        P(B(A0, A1, O1 - T, O1), 7.1, 8.7),
        P(B(A0, A1, O0, O0 + T), 7.1, 8.7),
        P(B(A0, A0 + T, O0 + T, O1 - T), 7.1, 8.7),
        P(B(A1 - T, A1, O0 + T, O1 - T), 7.1, 8.7),
        # the entrance
        P(B(-9.1, -1.7, O1 - T, -14.4), 0, 9.4),
        # the raised studio roofs, and the skylight behind the entrance
        P(B(-19.4, -8.4, -38.2, -28.4), 7.1, 10.7),
        P(B(-0.6, 6.4, -38.2, -27.6), 7.1, 10.7),
        P(B(-6.0, -0.6, -25.4, -20.0), 7.1, 8.6, 1.2, 'hipped'),
    ]
    g = ['...........',
         '...........',
         '...#.#.#...',
         '#.#.###.#.#',
         '###########',
         '###########',
         '####...####',
         '####...####',
         '####...####',
         '####...####',
         '####...####']
    return {'o': [B(A0, A1, O0, O1)], 'p': p, 'v': 330, 'g': g}
