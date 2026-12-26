"""Surinaams Museum, Fort Zeelandia, Paramaribo: a small five-sided fort by the river, four brick houses round its paved court.

Positions are traced from the Esri satellite view; OpenStreetMap's outline of the fort agrees with it. Photographs on Wikimedia
Commons: a drone view into the court from the north-west and the gate side from outside. Heights are scaled from people at the
gate: outer wall about 4.6 m, house ridges about 11 m, gatehouse about 10 m; none is published. The river side has been seen only
from above. The wooden houses of the old officers' row outside the wall are separate buildings and are left out. `along` runs
east, `out` south.
"""


def draw(h):
    s = h.site(90, 5.8252, -55.1497)
    # A point of the 1000-pixel satellite picture, 0.12 m to the pixel.
    px = lambda *q: s.ring([((x - 500) * 0.12, (y - 500) * 0.12) for x, y in q])
    p = []

    def add(ring, base, top, roof=0, shape='', face=None):
        p.append([[ring], base, top, roof, shape, face, 0])

    # Houses: north (with the arched gallery at its foot), east, south on the river, west.
    add(px((490, 303), (616, 386), (585, 430), (458, 350)), 0, 11.0, 4.8, 'gabled')
    add(px((455, 366), (566, 432), (556, 446), (445, 380)), 0, 3.4)
    add(px((568, 430), (655, 448), (636, 553), (549, 540)), 0, 11.0, 4.6, 'gabled')
    add(px((417, 574), (597, 555), (584, 638), (406, 652)), 0, 11.2, 4.6, 'gabled')
    add(px((424, 562), (540, 550), (541, 561), (423, 574)), 0, 3.8, 1.0, 'skillion', 354)
    add(px((300, 476), (354, 456), (400, 568), (345, 592)), 0, 10.4, 4.4, 'gabled')
    # Dormers: three each side on the south house, two on the court side of the east one, one on the west one.
    for i in range(3):
        x, y = 440 + i * 50, 583 - i * 5.4
        add(px((x - 6, y - 8), (x + 6, y - 9), (x + 7, y + 6), (x - 5, y + 7)), 7.0, 9.4, 0.9, 'gabled')
        add(px((x - 6, y + 39), (x + 6, y + 38), (x + 7, y + 52), (x - 5, y + 53)), 7.0, 9.4, 0.9, 'gabled')
    for x, y in ((572, 462), (564, 508)):
        add(px((x - 7, y - 7), (x + 8, y - 4), (x + 6, y + 8), (x - 9, y + 5)), 7.0, 9.4, 0.9, 'gabled')
    # Gatehouse with its pyramid roof, and the shed beside it, both on the rampart.
    add(px((362, 395), (403, 362), (428, 396), (393, 430)), 0, 10.0, 3.0, 'pyramidal')
    add(px((325, 430), (357, 402), (383, 438), (350, 458)), 0, 6.4, 1.2, 'skillion', 315)
    # The outer wall on the gate side and between the houses.
    add(px((312, 420), (434, 316), (446, 320), (440, 330), (360, 396), (324, 432)), 0, 4.6)
    add(px((434, 316), (490, 303), (484, 316), (446, 330)), 0, 4.6)
    add(px((294, 474), (312, 420), (324, 432), (330, 456), (302, 478)), 0, 4.6)
    add(px((616, 386), (626, 376), (652, 440), (640, 445), (606, 408)), 0, 4.6)
    # Two bastions to the river, their parapets, and the green-roofed porch between them.
    add(px((316, 630), (386, 610), (404, 652), (418, 690), (326, 726)), 0, 4.6)
    add(px((326, 726), (418, 690), (424, 700), (328, 745)), 0, 5.4)
    add(px((597, 556), (640, 570), (648, 690), (556, 684), (553, 642), (584, 638)), 0, 4.6)
    add(px((556, 684), (648, 690), (668, 700), (668, 716), (556, 700)), 0, 5.4)
    add(px((412, 654), (550, 641), (555, 706), (420, 714)), 0, 5.6, 1.4, 'skillion', 175)
    outline = [px((294, 474), (312, 420), (434, 316), (490, 303), (626, 376), (655, 448), (636, 553), (640, 570), (648, 690), (668, 716), (556, 700),
                  (420, 714), (328, 745), (316, 630), (345, 610), (345, 592))]
    # Its mark: the gate side, the wall with its arch, the pyramid roof over it between the brick gables.
    mark = ['.#.......#.',
            '###..#..###',
            '###.###.###',
            '###########',
            '#.#######.#',
            '###########',
            '####...####',
            '####...####']
    # From the trees on the north-west, over the gate into the court.
    return {'o': outline, 'p': p, 'v': 160, 'g': mark}
