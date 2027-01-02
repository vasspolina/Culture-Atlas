"""Wyeside Arts Centre, Castle Street, Builth Wells: the former market hall beside the Wye bridge, and its river wing.

Outline: OpenStreetMap way 886482645. Heights: Welsh Government 1 m lidar, laid on the outline with a shift of 2 m,
and measured from the street in front: hall eaves 8.7 m, ridge 13.9 m, river wing 4.6 to 6.6 m. The clock turret reads
17.2 m in the lidar; its tip, 18.2 m, is scaled from a front photograph. The river bank falls about 5 m behind the
building, which the drawing leaves out. The tiny gablets at the ends of the ridge are left out.
`along` runs east-north-east with the long front on Castle Street, `out` runs towards the street.
"""


def draw(h):
    s, p = h.site(66, 52.150077, -3.4002395), h.part
    plan = [(-20, -12.6), (8.9, -12.6), (8.9, 10), (-20, 10)]
    return {'o': [s.ring(plan)], 'p': [
        p(s.box(-20, 8.9, -1.6, 10), 0, 13.9, 5.2, 'hipped'),                 # market hall
        s.slope(((-14.8, -12.6), (8.9, -12.6)), ((-14.8, -1.6), (8.9, -1.6)), 4.6, 6.7),
        p(s.box(-14.8, 8.9, -12.6, -1.6), 0, 4.6),                            # river wing
        s.slope(((-20, -12.6), (-20, -1.6)), ((-14.8, -12.6), (-14.8, -1.6)), 5.0, 7.7),
        p(s.box(-20, -14.8, -12.6, -1.6), 0, 5.0),                            # its end by the bridge
        p(s.box(-5.9, -4.1, 3.5, 5.3), 12.9, 15.0),                           # clock turret
        p(s.box(-6.1, -3.9, 3.3, 5.5), 15.0, 18.2, 3.2, 'pyramidal'),
    ], 'v': 20, 'g': ['....#......',
                      '...###.....',
                      '..#######..',
                      '.#########.',
                      '###########',
                      '#.#.#.#.#.#',
                      '#.#.#.#.#.#',
                      '###########']}
