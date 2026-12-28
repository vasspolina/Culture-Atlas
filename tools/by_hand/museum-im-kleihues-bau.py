"""Museum im Kleihues-Bau, Kornwestheim: built as the gallery of the city to designs by Josef Paul Kleihues, clad in Cannstatt
travertine (kleihues.com).

A tall windowless hall with nine saw-tooth skylights, their glass sloping to the north, runs into a flat-roofed block of the
same height. The block's west wall runs on alone past the hall, and a low flat wing with the entrance lies in front of it. A
half-round pavilion, one storey high, stands turned at the western side. Along the east side the hall's wall is lower and
glazed above, between upright white fins.

Measured: outline (state aerial), heights (Baden-Wuerttemberg's open 1 m lidar): walls 10.2 m, saw teeth to 12.9, low wing 4.0,
pavilion 4.7, east wall 5.4. Seen in photographs: all sides and the roofs from above.
Estimated: the thickness of the free wall and the fins. Left out: the round holes in the fins, the ribs on the pavilion's roof,
the steps and ramp on the square.

`along` runs north with the hall (bearing 9), `out` runs east, away from the square.
"""
from math import cos, radians, sin


def draw(h):
    B = 9
    s = h.site(B, 48.85852, 9.186738)
    r, part = s.ring, h.part

    def lean(pts, low, top, fall, base=None):
        q = part(r(pts), low if base is None else base, top, top - low, 'skillion')
        q[5] = round(fall % 360, 1)
        return q

    W, T = 10.2, 12.9
    west = lambda a: -4.6 + (a + 13) * 0.0686                      # the hall's west wall
    skew = 0.097                                                   # its cross walls lean a little out of square
    p = [part(r([(-28.9, -4.1), (-13.2, -5.4), (-12.3, 8.3), (-28.3, 7.6)]), 0, W),               # the flat block
         part(r([(-13.2, -5.4), (5.6, -7.6), (5.7, -7.0), (-13.2, -4.8)]), 0, W),                 # its wall, running on
         part(r([(-29.4, -7.8), (5.7, -10.9), (6.5, -3.2), (-13.0, -4.6), (-28.9, -4.1)]), 0, 4.0),   # the low wing
         part(r([(-13.0, -4.6), (22.0, west(22)), (22.9, 6.7), (-12.4, 6.7)]), 0, W),             # the hall
         part(r([(22.0, west(22)), (22.4, west(22)), (23.3, 9.2), (22.8, 9.2)]), 0, W)]           # its north wall
    n, d = 9, 3.89
    for k in range(n):
        a = -12.85 + k * d
        c = a + d
        p.append(lean([(a + skew * west(a), west(a)), (c + skew * west(c), west(c)), (c + skew * 6.7, 6.7), (a + skew * 6.7, 6.7)], W, T, B - 5.5))
    p.append(lean([(-12.3, 6.7), (22.8, 6.7), (22.8, 9.0), (-12.2, 9.0)], 5.4, W, B + 90, 0))     # the glazed slope on the east side
    for k in range(1, n):
        a = -12.85 + k * d + skew * 7.8
        p.append(part(s.box(a - 0.15, a + 0.15, 6.7, 9.0), 5.4, W))                                # its fins
    ca, co, R = -18.6, -20.7, 11.3
    arc = [(ca + R * cos(radians(40 + 10 * i)), co + R * sin(radians(40 + 10 * i))) for i in range(19)]
    p.append(part(r(arc), 0, 4.7))                                                                  # the half-round pavilion
    o = [r([(-28.9, -4.1), (-29.4, -7.8), (5.7, -10.9), (6.5, -3.2), (22.4, west(22)), (23.3, 9.2), (-12.3, 9.0), (-12.3, 8.3), (-28.3, 7.6)]), r(arc)]
    # Its mark: the saw-tooth roof over the blank wall, and the higher wall with the entrance beside it.
    mark = ['#..#..#....',
            '##.##.##...',
            '###########',
            '###########',
            '###########',
            '###########',
            '#######...#',
            '#######...#']
    # From the square, with the north end near, the teeth in profile.
    return {'o': o, 'p': p, 'v': 140, 'g': mark}
