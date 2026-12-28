"""Museo Jose Segrelles, Placa Pintor Segrelles 13, Albaida: the painter's house, designed and built by him.

(The painter as designer, and 1943: turisme.dival.es.) A white house of several joined volumes on a narrow lane by the parish church. The
middle one, with the horseshoe-arched door under a tiled canopy, ends in a deep tiled eave; to its left a front of large studio
windows with a set-back attic, to its right a lower three-storey wing. Behind lie a high terrace and lower rooms.

Sources: tourism photographs of the lane front from both ends, the cadastre's street photograph and parts (parcel 5424153YJ1052C),
IGN's aerial and its lidar of about 2010. Measured: outline and parts; roof levels, to about a metre. The ground falls some 5 m
from the lane to the street behind; heights here are above the lane, and the low yard rooms on that slope are left out.
Estimated from the photographs: the studio front's cornice and attic, the eave's overhang, the canopy.

Frame: h.site(100) at 38.842417, -0.519861: `along` runs east to the lane, `out` south along it, in metres.
"""


def draw(h):
    s = h.site(100, 38.842416666, -.519861111)

    def P(pts, base, top, roof=0, shape='', fall=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = fall
        return q
    o = [(-10.3, -7.7), (-10.1, -9), (-9.2, -14.4), (-8.6, -14.3), (-7.6, -18), (-6.4, -17.8), (-5.2, -17.1), (-1.1, -14.4), (5.2, -10.2),
         (4.6, -6.2), (3.3, 3.6), (3, 5.5), (-6.3, 4.5), (-12.1, 3.8), (-11.4, -2.1)]
    return {'o': [s.ring(o)], 'p': [
        P([(-3.3, -7.2), (4.6, -6.2), (3.85, -.6), (-3.9, -1.6)], 0, 10.5),                               # the house with the door
        P([(-3.3, -7.2), (5.4, -6.1), (4.65, -.5), (-3.9, -1.6)], 10.5, 11.7, 1.1, 'skillion', 107),       # its roof, over the lane
        P([(4.4, -4.9), (5.5, -4.75), (5.15, -2.1), (4.05, -2.25)], 3.2, 3.9, .6, 'skillion', 107),        # canopy over the door
        P([(-7.4, -9.6), (-3.3, -9.9), (-3.3, -7.2), (-3.9, -1.6), (-4.5, -1.4), (-7.2, -1.7)], 0, 10),    # high terrace behind
        P([(-10.3, -7.7), (-7.4, -7.4), (-7.2, -1.7), (-11.4, -2.1)], 0, 11, .8, 'skillion', 280),         # west rooms
        P([(-4.5, -1.6), (3.85, -.6), (3.3, 3.6), (-5.1, 2.3)], 0, 8.6),                                   # studio front
        P([(-4.5, -1.6), (2.9, -.7), (2.4, 3.4), (-5.1, 2.3)], 8.6, 10.3),                                 # its attic, set back
        P([(-5.1, 2.3), (3.3, 3.6), (3, 5.5), (-6.3, 4.5)], 0, 8.6),                                       # south end, a terrace on top
        P([(-11.4, -2.1), (-4.5, -1.4), (-5.1, 2.3), (-11.9, 1.5)], 0, 9.7, .8, 'skillion', 280),          # south-west rooms
        P([(-11.9, 1.5), (-5.1, 2.3), (-6.3, 4.5), (-12.1, 3.8)], 0, 8.2),
        P([(-.9, -14.2), (5.2, -10.2), (4.6, -6.2), (-1.6, -7)], 0, 9.2, 1.2, 'skillion', 107),            # north wing, to the lane
        P([(-5.2, -17.1), (-.9, -14.2), (-1.6, -7), (-3.3, -7.2), (-3.3, -9.9), (-7.3, -10.7)], 0, 9.2, 1.2, 'skillion', 285),
        P([(-10.3, -7.7), (-10.1, -9), (-9.2, -14.4), (-8.6, -14.3), (-7.6, -18), (-6.4, -17.8), (-5.2, -17.1), (-7.3, -10.7),
           (-7.4, -7.4)], 0, 5.7)],                                                                        # low rear wing
        'v': 280, 'g': [
        '...#####...',
        '##.#####...',
        '####.#.####',
        '########.##',
        '#..##..####',
        '#..##..##.#',
        '###########',
        '#####...###',
        '#.###.#.#.#',
        '#.##.#.##.#',
        '#####.#####']}
