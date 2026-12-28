"""Castello Murat, Pizzo: the small Aragonese castle on the cliff above the sea. A block with leaning walls, a tall round tower beside the gate, a
lower and broader round tower at the street corner, a small court between them, and two plain upper rooms on the roof.

Measured: the plan, from dated satellite pictures (Esri, 17 Dec 2026, 26 Feb 2026, 1 Nov 2023) and OpenStreetMap way 316514667; the pictures lean, so walls
are good to about 1.5 m. Heights from cameras fitted to two photographs, good to about 1.5 m: wall top 13.2, west upper room 14.9, east upper room 16.3, tall tower
17, gate sill 6.6. No open height data was found for Calabria. Photographs: the gate side from the air (Adobe Stock 312373559) and the street corner
(freepik 35552943), thumbnails.
Estimated: the lean of the walls, the depth of the court (its floor is set level with the gate), the length of the bridge. Left out: the ditch, the street and
its walls, the row of corbels, the coat of arms. The ground drops towards the cliff; zero is the foot of the walls at the west corner.

Frame: h.site(53, 38.73546, 16.16034): `along` runs north-east, `out` south-east; the gate faces `-out`.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(53, 38.73546, 16.16034)
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    ax, ao, bx, bo = 3.8, -14.5, 5, 8.6                                                    # the two round towers
    disc = lambda a, o, q, n=20: [(a + q * cos(i * 2 * pi / n), o + q * sin(i * 2 * pi / n)) for i in range(n)]
    west = [(-14.5, -10.2), (-5.5, -11.2), (-4.9, -8), (-3.6, -7.8), (-3.4, -5), (-2.5, -5), (-.8, 5), (1, 9), (-11, 9.8)]
    return {
        'o': [s.ring([(-16, -11.6), (-5.5, -11.7), (-1.6, -12)] + disc(ax, ao, 6.3)[9:] + disc(ax, ao, 6.3)[:5]
                     + [(5.2, -5.3), (6.2, 2.5)] + disc(bx, bo, 6.4)[-4:] + disc(bx, bo, 6.4)[:9] + [(-11.8, 13)])],
        'p': [
            r(west, 0, 13.2),                                                              # the block
            r([(-16, -11.6), (-5.5, -11.7), (-3.4, -5), (-1.2, 5), (1, 12.8), (-11.8, 13)], 0, 13, 12.9, 'mansard'),   # its leaning foot
            r([(-13.8, -9.4), (-5.9, -10.3), (-5.3, -7.4), (-3.9, -7.2), (-1.4, 5), (-.6, 8.2), (-10.5, 8.8)], 13.2, 14.9),   # west upper room
            r([(-2.5, -5.2), (4.2, -5.3), (6.2, 4.6), (5, 8.6), (1, 9), (-.8, 5)], 0, 13.2),
            r([(-2.3, -5), (3.5, -5.1), (4.7, 4.7), (-.9, 5.2)], 13.2, 16.3),              # east upper room
            r(disc(ax, ao, 5.4), 0, 17),                                                   # tall tower by the gate
            r(disc(ax, ao, 6.3), 0, 16.8, 16.7, 'mansard'),
            r(disc(bx, bo, 4.4), 0, 13.2),                                                 # low tower at the street corner
            r(disc(bx, bo, 6.4), 0, 12.4, 12.3, 'mansard'),
            r([(3.6, -9.8), (4.7, -9.8), (5.2, -5.3), (4.1, -5.3)], 0, 12.6),              # wall between the towers
            r([(-5.5, -11.2), (-4.4, -11.4), (-4.2, -10.2), (-5.3, -10)], 0, 12.2),        # gate: two jambs and the wall over the arch
            r([(-2.6, -11.6), (-.6, -11.9), (-.4, -10.7), (-2.4, -10.4)], 0, 12.2),
            r([(-4.4, -11.4), (-2.6, -11.6), (-2.4, -10.4), (-4.2, -10.2)], 9.4, 12.2),
            r([(-5.3, -10), (-.4, -10.7), (3.6, -9.8), (4.1, -5.3), (-3.4, -5), (-4.9, -8)], 0, 6.6),   # court
            r([(-5, -14.2), (-2.6, -14.5), (-2.3, -10.4), (-4.4, -10.2)], 5.8, 6.6),       # bridge to the gate
            r([(-5.4, -19), (-3, -19.3), (-2.6, -14.5), (-5, -14.2)], 0, 6.6),
        ],
        'v': 137,
        'g': ['.####......',
              '.####......',
              '.####..####',
              '.##########',
              '.#####.####',
              '.####...###',
              '#####...###',
              '#####...###'],
    }
