"""Seoul Arts Center: the round Opera House with its hat-shaped roof, the fan-shaped Concert Hall, the two halves of the
Hangaram museums along the road and the Calligraphy Museum.

The outlines of the Opera House, the Concert Hall and the Calligraphy Museum are OpenStreetMap's. The two stage towers,
the roofs and the museums are placed from an aerial picture, corrected for its lean. The heights are estimates: the
Opera House, 16.5 m to its brim, 31 m to the top of the hat and 26 m to its stage towers, is scaled in
photographs against the mapped 101 m width; the fan roof (13 m rising to 23 m) is scaled from its wall in the aerial
picture; the museums (12 m) and the Calligraphy Museum (17 m) are read from views over the site. The road lies lower than the
square, which is not drawn. The training centre and the National Gugak Center beside it are left out.
`along` runs east (72.4 degrees), parallel to the front of the Concert Hall; `out` runs south to the hill.
"""
import math


def draw(h):
    s = h.site(72.4, 37.47925, 127.01365)       # the Opera House
    k = h.site(72.4, 37.4791, 127.0117)         # the Concert Hall
    m = h.site(72.4, 37.480061, 127.013483)     # the Hangaram museums
    c = h.site(72.4, 37.478119, 127.012164)     # the Calligraphy Museum
    p = []
    # Opera House
    x, y = 10, 3
    back = [(41, -44), (61, -63), (66, -59), (73, -49), (77, -40), (80, -32), (90, -33), (91, -20), (100, -20), (98, 3), (87, 6), (85, 20),
            (80, 23), (74, 36), (61, 54), (44, 69), (19, 79), (-2, 78), (0, 50), (30, 40), (50, 10), (50, -15)]
    p += [h.part(s.ring(back), 0, 8),
          h.part(s.box(63, 87, -16, 13), 0, 26), h.part(s.box(87, 98, -20, 3), 0, 14),      # the stage tower and its wing
          h.part(s.box(8, 33, 50, 68), 0, 26)]                                             # the second tower
    for r, z0, z1 in ((52, 0, 5), (50.7, 5, 10), (44.5, 10, 14.5), (53.5, 14.5, 16.5), (49.5, 16.5, 17.5), (44.5, 17.5, 18.4), (33, 18.4, 19.4),
                      (10.5, 19.4, 21.8), (9, 21.8, 24.2), (7.4, 24.2, 28), (6.4, 28, 31)):
        p.append(h.part(s.circle(x, y, r, 48 if r > 20 else 24), z0, z1))
    for i in range(36):
        a = math.radians(10 * i + 5)
        if not (i in (35, 0, 34, 1) or 6 <= i <= 9):
            p.append(h.part(s.circle(x + 48.6 * math.cos(a), y + 48.6 * math.sin(a), 1, 8), 10, 14.5))
    # Concert Hall
    hall = [(-51.8, -38.6), (64.9, -38.9), (65, 17.1), (55.5, 24.9), (44.6, 30.6), (34.4, 34.3), (22.9, 37.2), (10.4, 40.3), (-6.8, 40.4),
            (-21.7, 38.2), (-34.5, 32.6), (-45.3, 27.2), (-51.6, 23.3)]
    grow = lambda f: k.ring([(6.6 + (a - 6.6) * f, (o - 1) * f + 1) for a, o in hall])
    p += [h.part(k.ring(hall), 0, 6.5), h.part(grow(1.05), 6.5, 7.6), h.part(grow(.99), 7.6, 8.7), h.part(grow(.92), 8.7, 9.5)]
    fan = [(-5, -37), (18, -37), (40.5, 12.5), (29, 18.5), (18, 21), (6.6, 22), (-5, 21), (-16, 18.5), (-27.5, 12.5)]
    p += [[[k.ring(fan)], 0, 23, 10, 'skillion', 342.4, 0],
          h.part(k.circle(6.6, -34, 11.5, 24), 0, 13),                                      # the round end to the road
          h.part(k.box(1, 12, 19, 26), 0, 13.5)]
    # The two halves of the Hangaram museums, with their stepped ends
    west = [(-105, -19), (-56, -22), (-56, 1), (-62, 1), (-62, 29), (-72, 29), (-85, 13), (-97, 1), (-105, -5)]
    east = [(31, -27), (91, -31), (99, -17), (99, 29), (83, 29), (83, 11), (61, 11), (61, -9), (31, -9)]
    p += [h.part(m.ring(west), 0, 12), h.part(m.ring(east), 0, 12), h.part(m.box(31, 61, -9, 9), 0, 8)]
    for i, (a, z) in enumerate(((-56, 10.5), (-47, 9), (-38, 7.5))):
        p.append(h.part(m.box(a, a + 9, -22 + 3 * i, 0), 0, z))
    for i, (a, z) in enumerate(((22, 10.5), (13, 9))):
        p.append(h.part(m.box(a, a + 9, -26 + 3 * i, -8), 0, z))
    for i in range(3):
        p.append(h.part(m.box(84 + 6 * i, 100 + 4 * i, 29 + 6 * i, 35 + 6 * i), 0, 11 - i))
    for i in range(6):                                                                     # the piers along the road
        p.append(h.part(m.box(-98 + 8 * i, -95.5 + 8 * i, -23.5, -18), 0, 13))
        p.append(h.part(m.box(37 + 9 * i, 39.5 + 9 * i, -32 - .4 * i, -25), 0, 13))
    # Calligraphy Museum
    p += [h.part(c.box(-66, -20, -36, -14), 0, 10), h.part(c.box(-20, -11.4, -38.5, -10), 0, 14),
          h.part(c.box(2, 15, -38, -10), 0, 14), h.part(c.box(15, 27, -39.6, -11), 0, 10),
          h.part(c.box(-11.4, 2, -39, -9), 0, 13.5)]
    for i in range(4):
        w = 6.7 * math.sqrt(1 - ((i + .3) / 4) ** 2)
        p.append(h.part(c.box(-4.7 - w, -4.7 + w, -39, -9), 13.5 + .9 * i, 14.4 + .9 * i))
    for a in (-66, -48.6, -30.9):
        p.append(h.part(c.box(a, a + 12.5, -38.5, -36), 0, 11))
    mark = ['....###....',
            '...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '.####.####.']
    circle = [(x + 52 * math.cos(math.radians(a)), y + 52 * math.sin(math.radians(a))) for a in range(90, 315, 8)]
    o = [s.ring(circle + back[1:18]), k.ring(hall), m.ring(west), m.ring(east), c.box(-66, 27, -39, -10)]
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
