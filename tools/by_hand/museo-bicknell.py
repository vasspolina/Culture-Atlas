"""Museo Bicknell, Bordighera (1886-88; Clarence Tait with Giovenale Gastaldi, says one of the pages on its history): one tall gabled hall with an
arcaded porch under a terrace on the garden front, an apse at the back and low tiled rooms round it.

Measured, from the Liguria region's survey of the west coast (layer L3165): the plan, the hall's eaves (26.1 m above sea) and those of the low rooms (19.9).
Ground is not measured at the walls: the survey has 17.0 m 25 m to the north and 14.0 m a few metres off the hall's south side. 16.8 is used, because
the low rooms' wall in the photographs is about 3 m high, not 6. So 9.3 and 3.1 m, good to about 1 m.
From photographs of the front and the back, scaled on the plan and those levels: ridge 12.4 m, porch 5.6 m to the top of its brick parapet with five arches,
apse about 9 m wide with eaves at 7.2 m, the flat-roofed strip on the north side 5.2 m. Aerials (Esri, region 2013-22) put the front gable about 3 m behind
the porch front. Estimated: the depth of the apse (3.2 m) and the slopes of the low roofs. Left out: the wisteria and its frame, chimneys.

`along` runs south-south-west (bearing 198), `out` west-north-west to the forecourt; the porch is the `+out` side.
"""
import math


def draw(h):
    s = h.site(198, 43.78208, 7.66785)
    b, r, part = s.box, s.ring, h.part
    def lean(ring, base, top, roof):      # a roof that falls away from the hall to the back
        q = part(ring, base, top, roof, 'skillion')
        q[5] = 108
        return q
    c, back = 11.3, -24.1
    apse = r([(c + 4.5 * math.cos(math.pi * i / 12), back - 3.2 * math.sin(math.pi * i / 12)) for i in range(13)])
    ps = [
        part(b(4.9, 17.6, back, -9.8), 0, 9.3),
        part(b(4.3, 18.2, back - .6, -9.2), 9.3, 12.4, 3.1, 'gabled'),
        part(apse, 0, 7.2),
        lean(apse, 7.2, 8.7, 1.5),
        lean(b(1.9, 17.6, -28.6, back), 0, 5.2, 2.1),
        part(b(17.6, 25.2, -28.6, -14.6), 0, 5.2, 2.1, 'hipped'),
        part(b(1.9, 4.9, back, -14.1), 0, 5.2),
        # porch: end piers, four columns, the wall over the arches, terrace and parapet
        part(b(4.9, 5.9, -9.8, -6.6), 0, 3.4),
        part(b(16.6, 17.6, -9.8, -6.6), 0, 3.4),
        part(b(4.9, 17.6, -9.8, -6.6), 3.4, 4.7),
        part(b(4.9, 17.6, -7, -6.6), 4.7, 5.6),
        part(b(4.9, 5.3, -9.8, -7), 4.7, 5.6),
        part(b(17.2, 17.6, -9.8, -7), 4.7, 5.6),
    ]
    for i in range(1, 5):
        a = 5.9 + 10.7 * i / 5
        ps.append(part(b(a - .22, a + .22, -7.15, -6.7), 0, 3.4))
    return {
        'o': [r([(1.9, -28.6), (25.2, -28.6), (25.2, -14.6), (17.6, -14.6), (17.6, -6.6), (4.9, -6.6), (4.9, -14.1), (1.9, -14.1)])],
        'p': ps,
        'v': 90,
        'g': ['.....#.....',
              '...#####...',
              '.####.####.',
              '.#########.',
              '.#.#.#.#.#.',
              '###########',
              '###########',
              '#..#.#.#..#',
              '#..#.#.#..#'],
    }
