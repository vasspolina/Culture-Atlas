"""China Millennium Monument (Zhonghua Shiji Tan), Beijing: the round altar that holds the art museum.

A stepped stone ring 85 m across stands round a tilted disc, the turning altar, with a tall needle leaning over it, and a
wide flight of steps climbs to it from the south. From photographs on Wikimedia Commons (the front from the south, near
and far, the south-east side from the road, and one from the CCTV Tower with the altar turned) and Esri's satellite
picture. The place and the 85 m are OpenStreetMap's and agree with the published diameter; the disc measures 47 m on the
satellite picture, and its published tilt of 19 degrees is used. The heights are scaled from the long view from the south,
taking the ring's width as known: ring about 18 m, high edge of the disc 28 m, tip of the needle about 46 m. One website
gives 39 m for the building's height without saying to what. The altar is drawn in its usual position, low side to the
steps. The long paved approach to the south, the bells, and the banner and its
round stand on the disc are left out.
`along` runs east, `out` runs south; the frame's origin is 14.5 m north of the altar's centre.
"""
import math

C = (5.5, 14.5)     # the altar's centre


def draw(h):
    s = h.site(90, 39.9104, 116.3152)
    a, o = C
    # The low storey under the ring.
    p = [h.part(s.circle(a, o, 42.5, 48), 0, 6.5)]
    # The stepped ring, open to the south where the steps come in.
    n = 7
    for i in range(n):
        r = 41 - 9 * i / (n - 1)
        p.append(h.part(s.arc(a, o, 24.5, r, 107, 433, 48), 6.5 + 11.5 * i / n, 6.5 + 11.5 * (i + 1) / n))
    # The tilted disc.
    disc = h.part(s.circle(a, o, 23.5, 48), 6.5, 28, 15.3, 'skillion')
    disc[5] = 180
    p.append(disc)
    # The needle: it stands near the disc's high edge and leans south, thinning as it goes.
    n = 26
    for i in range(n):
        f = (i + 0.5) / n
        w = 0.25 + 2.3 * (1 - f) ** 1.8
        c = o - 17 + 17 * f
        p.append(h.part(s.box(a - w, a + w, c - w - 0.6, c + w + 0.6), 22 + 24 * i / n, 22 + 24 * (i + 1) / n))
    # The steps from the approach up to the disc.
    n = 8
    for i in range(n):
        p.append(h.part(s.box(a - 13, a + 13, 52, 95 - 43 * i / n), 1.2 + 7.6 * i / n if i else 0, 1.2 + 7.6 * (i + 1) / n))
    for i in range(3):
        p.append(h.part(s.box(a - 7, a + 7, 34, 52 - 4 * i), 8.8 + 1.2 * i if i else 6.5, 8.8 + 1.2 * (i + 1)))
    turn = [math.radians(108 + 324 * i / 40) for i in range(41)]
    ring = s.ring([(a + 42.5 * math.cos(t), o + 42.5 * math.sin(t)) for t in turn] + [(a + 13, 95), (a - 13, 95)])
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '.###...###.',
            '####...####',
            '###.....###']
    return {'o': [ring], 'p': p, 'v': 0, 'g': mark}
