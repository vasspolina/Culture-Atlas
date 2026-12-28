"""Barkenhoff (Heinrich-Vogeler-Museum), Ostendorfer Strasse 10, Worpswede: a farmhouse that Heinrich Vogeler rebuilt from 1898 to 1908 into his house and
studio (worpswede-museen.de): the white house with the curved gable towards the garden, the studio wing with its pointed roof behind it, and the two
long tiled ranges round the yard.

Measured: Lower Saxony's open LoD2 building model, surface model (1 m, 2025) and 20 cm aerial of 2018. Heights are above the yard, 22.7 m above the sea: house
eaves 2.2, break of the roof 6, ridge 8.1; curved gable 8.3; studio roof 4.4 to 10.5; flat link 3.4; yard range ridges 6.8 and 5.4; long range 3.5 to 6.7.
OpenStreetMap's outlines are 1.5 to 4 m off at the house.
Worked out from a frontal photograph (Bing image search thumbnails; others from the south-east and the north-east): the steps of the curved gable,
to about 0.3 m.
The back of the studio wing was seen only from above. Left out: the terrace wall and steps in the garden, dormers, urns, chimneys, roof lights.

Frame: h.site(93, 53.215666, 8.931745): `along` runs east to the garden, `out` south. The house stands 15 degrees off it: H() takes metres from
its south-east corner, northwards along the front and back from it.
"""
import math


def draw(h):
    s = h.site(93, 53.215666, 8.931745)
    b, r = s.box, s.ring
    T = math.radians(15.1)
    ca, sa = math.cos(T), math.sin(T)
    FRONT, BACK, NORTH, SOUTH = 108, 288, 18, 198

    def H(u0, u1, w0, w1):
        return r([(17.1 + u * sa - w * ca, 1 - u * ca - w * sa) for u, w in ((u0, w0), (u1, w0), (u1, w1), (u0, w1))])

    def slope(ring, lo, hi, falls):
        """A roof that falls towards the bearing given."""
        q = h.part(ring, lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = falls
        return q

    def wall(pts, top, t=.4):
        """A thin wall along a line."""
        out = []
        for i, (a, o) in enumerate(pts):
            (x, y), (X, Y) = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
            n = math.hypot(X - x, Y - y)
            out.append((a - (Y - y) / n * t, o + (X - x) / n * t))
        return h.part(r(pts + out[::-1]), 0, top)

    E, K, R = 2.2, 6, 8.1
    P = [
        # house: walls, the steep lower roof and the flatter upper one
        h.part(H(0, 13.8, 0, 8.8), 0, E),
        h.part(H(0, 13.8, 1.7, 7.1), E, K),
        slope(H(0, 13.8, 0, 1.7), E, K, FRONT),
        slope(H(0, 13.8, 7.1, 8.8), E, K, BACK),
        slope(H(0, 13.8, 1.7, 4.4), K, R, FRONT),
        slope(H(0, 13.8, 4.4, 7.1), K, R, BACK),
        # curved gable to the garden and the roof behind it
        h.part(H(3.8, 11.3, -1.2, .3), 0, 4.2),
        h.part(H(4.4, 10.7, -1.2, -.7), 4.2, 4.6),
        h.part(H(4.85, 10.25, -1.2, -.7), 4.6, 5.1),
        h.part(H(5.15, 9.95, -1.2, -.7), 5.1, 6.9),
        slope(H(5.05, 7.55, -1.3, -.7), 6.9, 8.3, SOUTH),
        slope(H(7.55, 10.05, -1.3, -.7), 6.9, 8.3, NORTH),
        slope(H(3.8, 7.55, -.7, 4.4), 4.2, 8, SOUTH),
        slope(H(7.55, 11.3, -.7, 4.4), 4.2, 8, NORTH),
        h.part(H(3.8, 11.3, -.7, 1.7), 0, 4.2),
        # wing behind the house
        h.part(H(3.9, 13.8, 8.8, 12.4), 0, 4.2),
        slope(H(3.9, 8.85, 4.4, 12.4), 4.2, 8, SOUTH),
        slope(H(8.85, 13.8, 4.4, 12.4), 4.2, 8, NORTH),
        # studio with its pointed roof, bay to the north, flat link to the yard range
        h.part(r([(-5.5, -12.9), (-3.9, -18.9), (8.6, -15.5), (7.1, -9.6)]), 0, 10.5, 6.1, 'pyramidal'),
        h.part(r([(-1.8, -18.3), (.2, -19.4), (4.7, -18.2), (5.7, -16.3)]), 0, 7.3),
        h.part(r([(-4.7, -3), (-1.6, -11.9), (2.4, -10.7), (1.5, -3)]), 0, 3.4),
        # yard range, with the lean-to behind it
        h.part(b(-5.6, 3.2, -3, 10.7), 0, 6.8, 3.6, 'gabled'),
        h.part(b(-8.4, -5.6, -3, 13.7), 0, 3.3),
        h.part(b(-5.5, 1.8, 10.7, 21.2), 0, 5.4, 1.8, 'gabled'),
        # long range to the east
        h.part(b(1.6, 35.2, 12.6, 20.2), 0, 6.7, 3.2, 'gabled'),
    ]
    house = H(0, 13.8, 0, 12.4)
    return {
        'o': [r([(-5.5, 21.2), (1.8, 21.2), (1.8, 20.2), (35.2, 20.2), (35.2, 12.6), (3.2, 12.6), (3.2, -3), (2.4, -10.7), (7.1, -9.6), (8.6, -15.5),
                 (5.7, -16.3), (4.7, -18.2), (.2, -19.4), (-1.8, -18.3), (-3.9, -18.9), (-5.5, -12.9), (-1.6, -11.9), (-4.7, -3), (-8.4, -3),
                 (-8.4, 13.7), (-5.5, 13.7)]), house, H(3.8, 11.3, -1.2, 0)],
        'p': P,
        'v': 275,
        'g': ['.....#.....',
              '....###....',
              '...#####...',
              '.####.####.',
              '.#########.',
              '####.#.####',
              '###########',
              '#.#.#.#.#.#',
              '###.#.#.###'],
    }
