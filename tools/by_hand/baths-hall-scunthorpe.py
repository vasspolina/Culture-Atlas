"""The Baths Hall, Doncaster Road, Scunthorpe: a theatre and concert hall opened in 2011 behind the kept brick front
building of the town's old baths, with a glazed foyer under a long rounded canopy and a tall red box over the auditorium.

Measured: all heights and the plan of the parts, from the Environment Agency's open 1 m lidar (first return), counted
from the pavement at the entrance (45.2 m above sea) and moved 1.5 m north onto the OpenStreetMap outline (way 115117497).
That outline also takes in the yards on the east side, which are left out here. Flat roofs with a parapet are drawn at
the parapet's height. Seen in photographs: the street front, both front corners, and the whole building from above.
Estimated: the underside of the canopy (8 m), the line of the glass below it, the tops of the two brick gables (10 m).
Chimneys, plant and ducts on the roofs are left out.
`along` runs at 85.3 degrees (east along Doncaster Road), `out` at 175.3 degrees (south, away from the road).
"""
import math


def draw(h):
    s = h.site(85.3, 53.590275, -0.659242)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def fall(q, bearing):     # the way the roof falls, square to its ridge
        q[5] = bearing
        return q
    bend = [(-24.6 - 4 * math.sin(math.radians(x)), -30.8 - 4 * math.cos(math.radians(x))) for x in range(90, -1, -15)]
    canopy = [(-19.4, -25), (-28.6, -25)] + bend + [(-14, -34.2), (-3.9, -32.6), (-3.9, -25)]
    p = [
        # the auditorium box, wider in the middle, and the sloping end over the stage
        B(-19.4, 11.7, -25.3, 7, 0, 16.7),
        B(-22, -19.4, -2.4, 7, 0, 16.7),
        B(11.7, 14.9, -10.5, 6.6, 0, 16.7),
        B(-15.6, 8.6, 7, 27.4, 0, 16.7),
        fall(B(-15.6, 8.6, 27.4, 31.8, 0, 15.8, 3, 'skillion'), 175.3),
        # the glazed foyer and its canopy
        B(-26.4, -3.9, -32.2, -25, 0, 8.0),
        P(s.ring(canopy), 8.0, 9.2),
        # the white stair block and the entrance beside it
        B(-3.9, 5, -33.5, -25, 0, 10.2),
        B(5, 14.4, -30.2, -20, 0, 9.4),
        B(5, 14.4, -33.2, -30.2, 0, 5.1),
        # the steps along the entrance and the old front
        B(5, 27, -35.6, -33.2, 0, 0.6),
        B(5, 27, -36.4, -35.6, 0, 0.3),
        # the old baths: a front range and two legs round a flat roof
        fall(B(14.4, 30.4, -33.5, -28.5, 0, 9.7, 1.4, 'gabled'), 175.3),
        fall(B(14.4, 19.4, -31, -20.5, 0, 9.6, 1.4, 'gabled'), 85.3),
        fall(B(25.4, 30.4, -31, -20.5, 0, 9.6, 1.4, 'gabled'), 85.3),
        B(19.4, 25.4, -28.5, -20.5, 0, 7.3),
        fall(B(16.7, 20.3, -33.8, -31, 0, 10.0, 1.6, 'gabled'), 85.3),
        fall(B(24.7, 28.3, -33.8, -31, 0, 10.0, 1.6, 'gabled'), 85.3),
        # white blocks on both sides of the auditorium
        B(11.7, 26.8, -20.5, -9.5, 0, 10.5),
        B(-30.4, -19.4, -24.6, -4.6, 0, 10.2),
        # lower ranges along the west side, with a stair at the back corner
        B(-25.8, -15.6, -4.6, 31.6, 0, 6.2),
        B(-20, -15.6, 25.5, 32.6, 0, 9.3),
        # lower ranges along the east side, the plant enclosure and the loading bay
        B(14.4, 26.8, -9.5, -5.5, 0, 5.3),
        B(14.4, 17.7, -5.5, 1.5, 0, 5.5),
        B(12.4, 17.8, 1.5, 16.4, 0, 10.5),
        B(8.6, 12.4, 6.6, 13, 0, 7.0),
        B(8.6, 31, 12.6, 20.6, 0, 6.6),
        B(8.6, 21, 20.6, 31.6, 0, 6.1),
    ]
    outer = [(-30.4, -24.6), (-28.6, -25)] + bend + [(-14, -34.2), (-3.9, -33.5), (5, -33.5), (5, -36.4), (27, -36.4), (27, -33.5),
             (30.4, -33.5), (30.4, -20.5), (26.8, -20.5), (26.8, -5.5), (17.7, -5.5), (17.8, 12.6), (31, 12.6), (31, 20.6), (21, 20.6),
             (21, 31.6), (-15.6, 31.8), (-15.6, 32.6), (-20, 32.6), (-20, 31.6), (-25.8, 31.6), (-25.8, -4.6), (-30.4, -4.6)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 170,
            'g': ['...........',
                  '...#######.',
                  '...#######.',
                  '...#######.',
                  '.#.#######.',
                  '###..######',
                  '#########..',
                  '#.#.#.#.#..',
                  '###.#.#.#..',
                  '#########..']}
