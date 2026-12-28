"""Museo de Altamira, Santillana del Mar, by Juan Navarro Baldeweg (project and works 1994-2000): a long low museum set into a slope that
faces north, a short walk from the cave it is named after.

Two blocks side by side. The eastern one holds the full-size copy of the cave under a single grass roof that follows the hill down to the
north, cut across by five narrow lines of roof lights; a lower eave runs round its west, south and east sides. The western one is the
museum: strips of grass roof in steps, with long metal roof lights that stand up toward the north and slope back to the south, and a paved
flat roof over the entrance hall.

Sources: the architect's roof plan, north elevation, four cross sections and photographs in the magazine Arquitectura no. 322 of 2000
(coam.org), the national aerial, the cadastre, OpenStreetMap and the national lidar. Measured on the aerial: outlines and roof lights. Scaled
from the sections, above the ground at the entrance: cave block 5 m on the north rising to 8.5 on the south, museum roofs 5.1 and 5.7, roof
lights 6.3 and 7.8, the low strip on the north front 3.7. The lidar gives 5.6 to 8.3 for the cave block. Estimated: the lower eave (3.8 to 6.9)
and the small roof lights over the cave (0.6 above the grass). The south side stands in a cutting in the hill, which is not drawn. Left out: the
terrace and walled gardens to the west, and the air-conditioning plant at the back.

Frame: h.site(90) at 43.3774, -4.12238: `along` runs east, `out` south, in metres.
"""


def draw(h):
    s = h.site(90, 43.3774, -4.12238)
    P, r = h.part, s.ring
    p = []

    def slope(pts, base, low, top, fall):
        q = P(r(pts), base, top, top - low, 'skillion')
        q[5] = fall
        p.append(q)

    # The cave block: the lower eave, then the grass roof, both falling north.
    eave = [(3.6, -11), (54, -14.2), (59.7, 21.8), (8.5, 25.8), (6.8, 16.5)]
    slope(eave, 0, 3.8, 6.9, 355)
    slope([(8.5, -10), (48.5, -13.2), (52.5, 17.8), (12, 21)], 0, 5, 8.5, 355)

    def lights(a0, a1, d):      # one line of roof lights, d metres back from the north edge
        z = 5 + 3.5 * d / 31.1
        o = lambda a: -10 + d - 0.08 * (a - 8.5)
        slope([(a0, o(a0)), (a1, o(a1)), (a1 + .2, o(a1) + 1.5), (a0 + .2, o(a0) + 1.5)], z - .6, z, z + .7, 175)

    for a0, a1, d in ((34, 48.5, 5), (34.5, 49, 10), (10.5, 35, 14.4), (11, 51, 19.6), (12, 51.5, 24.6)):
        lights(a0, a1, d)

    # The museum: entrance hall, roofs in strips, then the long roof lights.
    p.append(P(r([(-59.7, -16.3), (-54.2, -16.6), (-54.2, -8.6), (-18.4, -10.6), (-18.6, -19), (-1.5, -20.3), (-0.8, -8.3), (3.1, -8.5), (4.2, -0.4), (-57.8, 10.4)]), 0, 5.1))
    p.append(P(r([(-57.8, 10.4), (4.2, -0.4), (5.6, 10.8), (-55.3, 21.6)]), 0, 5.7))
    slope([(-54.2, -16.6), (-18.6, -19), (-18.4, -10.6), (-54.2, -8.6)], 0, 3.1, 3.7, 175)
    slope([(-53.8, 1.6), (-17.8, -4.6), (-17.2, -0.6), (-52.2, 6.7)], 4.8, 5.1, 6.3, 171)
    slope([(-33, 2.6), (-17.2, -0.4), (-16.6, 2.8), (-32.4, 5.2)], 4.8, 5.1, 6.3, 171)
    slope([(-53.6, 9.6), (-16.6, 3.2), (-15.8, 9.4), (-50.6, 16)], 5, 5.7, 7.8, 171)
    # Canopies over the two doors on the north front.
    p.append(P(r([(-10.2, -22.4), (-5, -22.8), (-4.8, -20.1), (-10, -19.7)]), 2.9, 3.2))
    p.append(P(r([(-35.2, -19), (-27.4, -19.5), (-27.3, -18.4), (-35.1, -17.9)]), 2.9, 3.2))
    museum = [(-59.7, -16.3), (-1.5, -20.3), (-0.8, -8.3), (3.1, -8.5), (5.6, 10.8), (-55.3, 21.6)]
    return {'o': [r(museum), r(eave)], 'p': p, 'v': 160, 'g': [
        '......##...',
        '.....####..',
        '...........',
        '.##...#####',
        '####.######',
        '###########',
        '...........',
        '###########',
        '###########',
        '####..#####',
        '####..#####']}
