"""Nomura Art Museum, Kyoto (opened 1984): a low tiled entrance wing across the front, two gables rising behind it.

From photographs of the entrance side (artagenda.jp and museum.or.jp) and two aerial pictures, which give the roofs. The year is
from a web listing of the museum. The greatest height, 8.8 m above the lowest ground, is the city's 3D model's (Project
PLATEAU); here the ridge stands 8.2 m above the forecourt. Estimated from the photographs: eaves 5.6 m under the main ridge, the
smaller gable 6.9 m, the entrance wing 3.7 m at the eaves and 5.6 m on top, the lower eaves round it 2.8 m. The north side is
known only from the air.
`along` runs 97.9 degrees (east, to the forecourt), `out` runs south.
"""


def draw(h):
    s = h.site(97.9, 35.01296, 135.79335)
    p = [
        # The long gallery wing under the main ridge, and the lower one beside it.
        h.part(s.box(-19.8, 9.6, .7, 9.3), 0, 5.6),
        h.part(s.box(-20.5, 10.5, 0, 10), 5.4, 8.2, 2.6, 'gabled'),
        h.part(s.box(-14.4, 8.4, -6, 1), 0, 4.8),
        h.part(s.box(-15, 9, -6.5, 3.7), 4.6, 6.9, 2.1, 'gabled'),
        # The entrance wing: walls, the lower eaves, the hipped roof.
        h.part(s.box(4.4, 14.8, -8.3, 8.6), 0, 2.8),
        h.part(s.box(3.4, 17, -9.4, 9.7), 2.8, 3.1),
        h.part(s.box(4.4, 15, -8.4, 8.7), 3.1, 3.6),
        h.part(s.box(3.9, 16, -9, 9.2), 3.6, 5.6, 1.9, 'hipped'),
    ]
    o = [(-20.5, 0), (-15, 0), (-15, -6.5), (3.4, -6.5), (3.4, -9.4), (17, -9.4), (17, 9.7), (10.5, 10), (-20.5, 10)]
    mark = ['...#.......',
            '..###......',
            '.#####.....',
            '#######....',
            '..#######..',
            '.#########.',
            '###########',
            '.#..##..#..',
            '.#..##..#..']
    return {'o': [s.ring(o)], 'p': p, 'v': 285, 'g': mark}
