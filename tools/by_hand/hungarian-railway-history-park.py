"""Hungarian Railway History Park, Tatai út 95, Budapest: the Orient Hall, a 34-stall engine shed of 1911 bent through
three quarters of a circle round its turntable, in the former North Depot of the state railways.

Measured: the hall's ring (inner radius 37 m, outer 64), its low annexes and the office wing
(OpenStreetMap, relation 3332346); the chimney's place, the turntable and the roof (Esri World Imagery).
Estimated: the hall's wall is about 9.5 m, scaled from people at its gates; the chimney about 41 m and the office wing 12.5,
from photographs (hungaryunlocked.com, vasuttortenetipark.hu) and from how far each leans in the aerial view. The fall of the
roof towards the outside, and the heights of the annexes, seen from the air only, are guesses. The park's
locomotives, the open half-circle of tracks to the west, a plain shed
by the entrance 230 m away and small outbuildings are left out.

`along` runs east and `out` south, from the middle of the turntable, about 105 m east of the pin.
"""
import math


def draw(h):
    s = h.site(90, 47.541944444 + 34.3 / 111320, 19.097777777 + 102 / 75150)
    part = h.part
    ri, ro = 37, 64

    def m(*pts):  # points as (east, north) of the pin
        return s.ring([(e - 102, 34.3 - n) for e, n in pts])

    p = []
    # The hall: seventeen lengths of two stalls each, from the south round by the east and north to the west.
    # Angles run from east (0) towards north (90); each length falls to the outside.
    first, last, n = -78, 192, 17
    step = (last - first) / n
    for i in range(n):
        a, b = math.radians(first + i * step), math.radians(first + (i + 1) * step)
        q = s.ring([(r * math.cos(t), -r * math.sin(t)) for r, t in ((ri, a), (ro, a), (ro, b), (ri, b))])
        out = (90 - (first + (i + .5) * step)) % 360
        p.append([[q], 0, 9.6, 1.6, 'skillion', round(out, 1), 0])
    # The office wing at its west end, the low annexes on the north.
    p.append(part(m((35, 20.3), (34.1, 24.7), (33.5, 32.8), (37.8, 33.3), (64.9, 33.2), (65.7, 26.7)), 0, 12.5))
    p.append(part(m((92.9, 97.7), (91.9, 109.8), (112, 110.4), (111.4, 98.2)), 0, 5.5))
    p.append(part(m((111.4, 98), (111.4, 107.2), (120.3, 105.6), (129.4, 102.6), (137.6, 98.6), (133.4, 90.1), (122, 95.4)), 0, 4.5))
    # The boiler chimney at the back.
    p.append(part(s.circle(68, 11, 2.3, 12), 0, 14))
    p.append(part(s.circle(68, 11, 1.9, 12), 14, 28))
    p.append(part(s.circle(68, 11, 1.5, 12), 28, 41))
    # The turntable: the pit's rim and the bridge across it, with the frame that carries its cable.
    t0 = math.radians(78)
    c, d = math.cos(t0), -math.sin(t0)

    def bar(r0, r1, w):
        return s.ring([(r0 * c - w * d, r0 * d + w * c), (r1 * c - w * d, r1 * d + w * c),
                       (r1 * c + w * d, r1 * d - w * c), (r0 * c + w * d, r0 * d - w * c)])
    p.append([[s.circle(0, 0, 12.6, 32), s.circle(0, 0, 11.9, 32)[::-1]], 0, .4, 0, '', None, 0])
    p.append(part(bar(-11.7, 11.7, 1.6), 0, 1.1))
    arc = lambda r, a0, a1, k: [(r * math.cos(math.radians(a0 + (a1 - a0) * i / k)), -r * math.sin(math.radians(a0 + (a1 - a0) * i / k))) for i in range(k + 1)]
    outline = s.ring(arc(ro, first, last, 30) + arc(ri, last, first, 24))
    # The shed from above, open to the south-west, with the turntable in the middle.
    mark = ['...#####...',
            '.#########.',
            '.###...###.',
            '###.....###',
            '##...#...##',
            '##..#.#..##',
            '.....#...##',
            '....#...###',
            '...#...###.',
            '..#...###..',
            '.#....##...']
    return {'o': [outline], 'p': p, 'v': 45, 'g': mark}
