"""Emanuel Vigeland Museum, Grimelundsveien 8, Oslo: a tall windowless brick hall under a low gabled roof, with a low porch on the north gable,
flat piers along the street side and a lower wing on the west.

Plan: OpenStreetMap, checked against the national lidar. Measured (lidar): hall eaves 11 m, ridge 14.8; street piers 10.5; west wing 6.4 to 7.8,
its south end a cross gable with ridge 7.7; porch 3.5 to 4.4; lean-to at the south 2.3 to 3.2.
Photographs show the north, east and south sides. The east piers are placed from lidar and photographs together, to about half a metre; the little
side porch between two of them (2.6 m) and the round doorsteps are estimated. The strip and figure on the north gable are left out.

`along` runs south (bearing 179) with the street side, `out` west, away from the street.
"""
import math

B = 179


def draw(h):
    s = h.site(B, 59.947028, 10.692694)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(a0, a1, o0, o1, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.box(a0, a1, o0, o1), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)
    # hall
    box(-20.3, 3, -1.9, 9, 11)
    plane(-20.3, 3, -1.9, 3.55, 11, 14.8, 0, -1)
    plane(-20.3, 3, 3.55, 9, 11, 14.8, 0, 1)
    # piers on the street side, and the little side porch
    for a0, a1 in ((-20, -18.2), (-14.2, -12.8), (-9.3, -7.9), (-4.4, -3), (.6, 2.6)):
        box(a0, a1, -2.6, -1.9, 10.5)
    box(-12.8, -9.3, -3.4, -1.9, 2)
    plane(-12.8, -9.3, -3.4, -1.9, 2, 2.6, 0, -1)
    # west wing
    box(-17.7, -6.6, 9, 14.9, 6.4)
    plane(-17.7, -6.6, 9, 14.9, 6.4, 7.8, 0, 1)
    box(-6.6, .4, 9, 14.9, 5.5)
    plane(-6.6, -3.1, 9, 14.9, 5.5, 7.7, -1, 0)
    plane(-3.1, .4, 9, 14.9, 5.5, 7.7, 1, 0)
    box(.4, 2.5, 9, 14.1, 2.3)
    plane(.4, 2.5, 9, 14.1, 2.3, 3.2, 1, 0)
    # north porch and its round steps
    box(-22.7, -20.3, .1, 7.2, 3.5)
    plane(-22.7, -20.3, .1, 7.2, 3.5, 4.4, -1, 0)
    for r, z in ((3.1, .2), (2.2, .4)):
        p.append(h.part(s.ring([(-22.7 - r * math.sin(math.pi * i / 12), 3.6 - r * math.cos(math.pi * i / 12)) for i in range(13)]), 0, z))
    o = [(-20.3, -1.9), (3, -1.9), (3, 9), (2.5, 9), (2.5, 14.1), (.4, 14.1), (.4, 14.9), (-17.7, 14.9), (-17.7, 9), (-20.3, 9), (-20.3, 7.2),
         (-22.7, 7.2), (-22.7, .1), (-20.3, .1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 215,
            'g': ['.....#.....',
                  '...#####...',
                  '..#######..',
                  '..#######..',
                  '..#######..',
                  '..#######..',
                  '..#######..',
                  '.#########.',
                  '.####.####.',
                  '.####.####.',
                  '###########']}
