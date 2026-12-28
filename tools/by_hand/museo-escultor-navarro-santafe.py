"""Museo Escultor Navarro Santafe, Calle Escultor Navarro Santafe 46, Villena: the sculptor's house and studio.

A two-storey white house in a street row, with a tiled roof whose ridge runs along the street, a tiled canopy over the door, and
lower rooms round a small yard behind. The museum is on the ground floor (turismovillena.com); the whole house is drawn, the
neighbours are not.

Sources: the cadastre (parcel 6186619XH8768N, the one at number 46: outline, storeys and its street photograph of 2015), the town's
tourism photographs of the door, IGN's aerial and its lidar of about 2010. Measured: outline; ridge about 8.5 m, rear rooms 5.5 to
6.5 m (coarse lidar cells). Estimated from the photographs: eaves 7.2 m, the canopy.

Frame: h.site(60, 38.634278, -0.863977): `along` runs east-north-east from the street into the plot, `out` south-south-east along
the street. The street front is at along -14.5.
"""


def draw(h):
    s = h.site(60, 38.634278, -0.863977)

    def P(pts, base, top, roof=0, shape='', fall=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = fall
        return q
    o = [(-14.7, -7.1), (-2, -6.3), (6.7, -5.8), (7.6, -1.2), (8.4, 2.8), (-1.8, 2.2), (-14.2, 1.6)]
    return {'o': [s.ring(o)], 'p': [
        P([(-14.7, -7.1), (-1.3, -6.3), (-1.0, 2.2), (-14.2, 1.6)], 0, 8.5, 1.5, 'gabled', 60),    # the house on the street
        P([(-1.3, -6.3), (1.8, -6.1), (1.8, -1.5), (-1.1, -1.7)], 0, 6.2),                         # terrace behind it
        P([(1.8, -6.1), (6.7, -5.8), (7.6, -1.2), (1.8, -1.5)], 0, 6.4, 1, 'skillion', 60),        # rear rooms
        P([(5.4, -1.3), (7.6, -1.2), (8.4, 2.8), (5.2, 2.5)], 0, 5.4),
        P([(-1.1, -1.7), (1.2, -1.5), (1.2, 2.3), (-1.0, 2.2)], 0, 3.4),                           # low room beside the yard
        P([(-15.6, -2.7), (-14.4, -2.7), (-14.3, .6), (-15.5, .6)], 3.1, 3.8, .6, 'skillion', 240),  # canopy over the door
    ], 'v': 60, 'g': [
        '###########',
        '.#########.',
        '.#########.',
        '.##.###.##.',
        '.##.###.##.',
        '.#########.',
        '.#####...#.',
        '.#.###.#.#.',
        '.#.###.#.#.',
        '.#.###.#.#.']}
