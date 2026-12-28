"""WUK, Vienna: the brick works and school on Währinger Straße, now workshops and an arts centre, round one large court.

The street front has a lower middle between two taller corner pavilions, the northern one with a canted corner. Two long
wings run back from them to a high rear block with a flat roof, and a small separate house stands in the court.
Measured, from Austria's open 1 m laser surface model (BEV, ALS), counted from 176.9 m above the sea, the pavement of the
street front: front eaves 15.7, the range behind it 20.4, pavilions 18.5 to 20, north wing 18.4, south wing 16.3 at the ridge, rear
block 26.9, court house 10.9. Plan: OpenStreetMap, checked on Austria's open aerial (basemap.at).
Seen in photographs: the street front from both ends, the canted corner, the court from above from two sides.
Estimated: the eaves of the wings (14 to 15.5) and the slope of the pavilion roofs. The rear street lies about 4 m higher.
Left out: a light shaft in the north pavilion, stair and lift glass, dormers, the portal's balcony, solar panels, sheds in the court.
`along` runs south-east with the street front; `out` south-west, into the court.
"""
import math


def draw(h):
    B = 134
    s = h.site(B, 48.2231, 16.3511)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def plane(pts, base, top, drop, a, o):
        """A sloping roof piece: `top` at its high side, falling by `drop` toward (a, o)."""
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def peak(pts, eaves, top, apex):
        """Walls to `eaves` and a low hipped roof: one plane from every side up to `apex`."""
        add(pts, 0, eaves)
        n = len(pts)
        for i in range(n):
            (a, o), (c, d) = pts[i], pts[(i + 1) % n]
            x, y = d - o, a - c
            if (apex[0] - a) * x + (apex[1] - o) * y > 0:
                x, y = -x, -y
            plane([(a, o), (c, d), apex], eaves, top, top - eaves, x, y)

    # The street front: low strip with a slight centre, the higher range behind it leaning to the court.
    add([(-8.5, -35.5), (18.4, -35.4), (18.5, -29.3), (-8.5, -29.3)], 0, 15.7)
    add([(1.2, -36.2), (8.6, -36.2), (8.6, -35.4), (1.2, -35.4)], 0, 15.7)
    plane([(-8.5, -29.3), (18.5, -29.3), (18.7, -19.8), (-8.4, -20)], 0, 20.4, 3, 0, 1)
    # The two corner pavilions.
    peak([(-28.1, -25.6), (-19.5, -36.2), (-8.5, -36.2), (-8.4, -18.2), (-24.9, -13.9)], 18.5, 20.2, (-17, -26))
    peak([(18.5, -36.3), (29.5, -36.1), (35, -24.4), (18.9, -16.4)], 18.5, 20, (24.5, -28))
    # The wings.
    add([(-24.9, -13.9), (-9.1, -18.1), (5.1, 34.8), (-10, 41.4)], 0, 18.4, 2.9, 'gabled')
    add([(-9.5, .7), (-.4, -1.8), (2.6, 9.4), (-6.5, 11.9)], 0, 17.1, 1.6, 'hipped')
    add([(-4.3, 26), (3.8, 23.6), (5.1, 28.4), (3.5, 28.8), (5.1, 34.8), (-1.8, 37.8)], 0, 19.6)
    add([(18.9, -16.4), (35, -24.4), (50.8, 13.8), (35.6, 19.3)], 0, 16.3, 2.3, 'gabled')
    # The rear block.
    add([(-10, 41.4), (5.1, 34.8), (36.2, 20.5), (50.8, 13.8), (58.3, 28.8), (16.3, 47.8), (-5.7, 57.8)], 0, 26.9)
    # The house in the court, with the head of its stair.
    add([(4.8, -7.2), (17.4, -10.6), (22.6, 8.8), (23.6, 13.4), (11.2, 16.7)], 0, 10.9)
    plane([(16.8, 7.3), (22.2, 5.9), (23.6, 13.4), (18.7, 14.7)], 10.9, 13.6, 1.9, 1, .3)

    outline = [(-19.5, -36.2), (-8.5, -36.2), (-8.5, -35.5), (18.4, -35.4), (18.5, -36.3), (29.5, -36.1), (35, -24.4), (50.8, 13.8), (58.3, 28.8),
               (16.3, 47.8), (-5.7, 57.8), (-10, 41.4), (-24.9, -13.9), (-28.1, -25.6)]
    court = [(-8.4, -20), (18.7, -19.8), (18.9, -16.4), (35.6, 19.3), (36.2, 20.5), (5.1, 34.8), (3.5, 28.8), (5.1, 28.4), (3.8, 23.6), (2.2, 24),
             (-1.4, 10.4), (2.6, 9.4), (-.4, -1.8), (-4.4, -.8), (-9.1, -18.1)]
    # Its mark: two taller corners, the lower middle with its gate, rows of round-headed windows.
    mark = ['###.....###',
            '#.#.....#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # From Währinger Straße, looking west along the front.
    return {'o': [s.ring(outline), s.ring(court)], 'p': p, 'v': 250, 'g': mark}
