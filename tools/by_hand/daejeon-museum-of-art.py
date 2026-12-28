"""Daejeon Museum of Art, in the Dunsan arts park.

Two long stone blocks side by side, their east ends cut to a slope, and over the southern one a square roof like an
upturned tray, wider at the top than below, standing on a drum of glass. In front a lower glazed part with a curved wall, an
upper terrace with an open frame of beams, and a broad ramp that curves up to it from the plaza in the south-west.
Plans: OpenStreetMap's outline, with the parts read off the Esri aerial (2 or 3 m off the map, moved to fit). Seen: from the
plaza to the south-west and from the garden to the south-east (Wikimedia Commons). No height is published. Measured off both
photographs by the 24 by 18 m tray: the blocks 15 to 15.5 m, the tray from 19 to 25 m; the glazed part 11 m, the terrace and
the top of the ramp 5 m, the frame 13.5 m and the link between the blocks are estimates.
Left out: the Ungno Lee museum beside it, the solar panels, sculptures, pool and plaza walls.
`along` runs east from the pin, `out` runs south.
"""


def draw(h):
    s = h.site(90, 36.3668, 127.3858)
    p = []

    def add(ring, base, top, roof=0, shape='', falls=None):
        p.append([[ring], base, top, roof, shape, falls, 0])

    # The north block, the link, the south block; the sloping east ends.
    add(s.box(-54.2, 31.5, -35.4, -20.3), 0, 15)
    add(s.box(31.5, 47, -34.8, -20.3), 0, 15, 15, 'skillion', 90)
    add(s.box(-31, 26, -20.3, -13.5), 0, 10)
    add(s.box(-37.5, 26, -13.5, 1.5), 0, 15.5)
    add(s.box(26, 38, -14.5, 3.9), 0, 15.5, 15.5, 'skillion', 90)
    add(s.box(-49, -37.5, -10.7, 1.5), 0, 5)
    # The tray on its glass drum.
    add(s.circle(-2.5, -7, 7.2, 28), 15.5, 19.6)
    for g, z0, z1 in ((4.6, 19, 19.9), (3.1, 19.9, 21), (1.8, 21, 22.3), (0.8, 22.3, 23.7), (0, 23.7, 25)):
        add(s.box(-14.5 + g, 9.5 - g, -17 + g * .8, 2.4 - g * .8), z0, z1)
    # The glazed part in front, its west end curved.
    add(s.ring([(-33, 1.5), (-11, 1.5), (-11, 14.4), (-17, 12), (-23, 9.6), (-28, 7.2), (-31.5, 4.8)]), 0, 11)
    add(s.box(-11, 21, 1.5, 12.4), 0, 11)
    add(s.box(21, 30, 1.5, 14.4), 0, 14)
    # The terrace, the frame of beams over it, the ramp.
    add(s.ring([(-2.2, 12.4), (36.5, 12.4), (36.5, 24.8), (12.6, 24.8), (12.6, 29.8), (-4.9, 29.7), (-2.2, 17.4)]), 0, 5)
    for a in (7.5, 12, 16.5, 21, 25.5):
        add(s.box(a, a + 1, 12.4, 21), 12.4, 13.6)
    add(s.box(7.5, 26.5, 20, 21), 12.4, 13.6)
    for a in (7.5, 25.5):
        add(s.box(a, a + 1, 20, 21), 5, 12.4)
    up = [(-44.6, 36.6), (-40.6, 32.2), (-33.3, 26.3), (-21.4, 20.6), (-11.1, 17.4), (-2.2, 17.3)]
    low = [(-33.8, 46.7), (-28.4, 40.2), (-20, 34.8), (-14.8, 32.1), (-10.1, 30.7), (-4.9, 29.7)]
    mid = lambda q, t: (q[int(t)][0] + (q[min(int(t) + 1, 5)][0] - q[int(t)][0]) * (t % 1), q[int(t)][1] + (q[min(int(t) + 1, 5)][1] - q[int(t)][1]) * (t % 1))
    for i in range(10):
        t0, t1 = i / 2, (i + 1) / 2
        add(s.ring([mid(up, t0), mid(up, t1), mid(low, t1), mid(low, t0)]), 0, 0.5 * (i + 1))
    o = [(36.5, 24.8), (36.5, 14.4), (30, 14.4), (30, 4), (38, 3.9), (38, -20.3), (47, -20.3), (47, -34.8), (-54.2, -35.4), (-54.2, -20.3),
         (-37.5, -20), (-37.5, -10.7), (-49, -10.7), (-49, 1.5), (-33, 1.5), (-28, 7.2), (-17, 12), (-11, 14.4), (-2.2, 14.5)] + up[::-1] + low + [(12.6, 29.8), (12.6, 24.8)]
    # The tray on its drum above the long block, and the ramp.
    mark = ['..#######..',
            '...#####...',
            '....###....',
            '###########',
            '###########',
            '###########',
            '.......####',
            '....#######',
            '.######....']
    return {'o': [s.ring(o)], 'p': p, 'v': 35, 'g': mark}
