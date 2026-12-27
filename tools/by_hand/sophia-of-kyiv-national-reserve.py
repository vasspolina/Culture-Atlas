"""National Reserve Sophia of Kyiv: Saint Sophia Cathedral with its domes, the bell tower on the square, and the monastery
buildings round them.

Plans are OpenStreetMap's outlines, checked on the aerial picture (Esri): the walls, apses, buttresses and the place of
each dome. The bell tower's 76 m is the height OpenStreetMap records; its tiers are divided on a square photograph of it.
The cathedral's heights come from a camera fitted to a photograph of the apses (Flickr), using the mapped plan: the
central drum's cornice 27 m, its cross 41, the green towers' cornices 20.5, the walls 14, the main apse 13.6. Views from
the bell tower and from the lawn (Flickr) settle which dome is which. Eaves and ridges of the monastery buildings
are estimated from their storeys. The precinct wall is left out.
`along` runs north-east, from the west front to the apses and the bell tower (bearing 56); `out` runs south-east.
"""
import math


def draw(h):
    s = h.site(56, 50.4528, 30.5144)
    part, ring, box = h.part, s.ring, s.box
    p = []

    def add(r, base, top, rise=0, shape='', down=None):
        q = part(r, base, top, rise, shape)
        q[5] = down
        p.append(q)

    def octa(a, o, r):
        return ring([(a + r * math.cos(math.pi * (i + .5) / 4), o + r * math.sin(math.pi * (i + .5) / 4)) for i in range(8)])

    # The cathedral: the two outer blocks and the lower middle of the west front between them.
    add(ring([(-21.2, -43.1), (-20.5, -23.4), (-11.3, -23.2), (-11.3, -4.2), (-20.0, -4.2), (-19.5, 15.0), (14.9, 14.0), (14.5, -3.0),
              (13.9, -14.7), (14.5, -22.3), (13.6, -31.2), (13.5, -35.0), (15.7, -36.2), (15.2, -43.6)]), 0, 14.0)
    add(ring([(-20.9, -23.4), (-11.3, -23.2), (-11.3, -4.2), (-20.2, -4.2)]), 0, 5.5)
    add(box(-12.0, -8.5, -20.0, -8.5), 5.5, 17.0, 3.0, 'round', 146)
    # The galleries' low roofs, and the cross of vaults under the middle dome.
    add(ring([(-20.2, 8.5), (-19.5, 15.0), (14.9, 14.0), (14.7, 7.5)]), 14.0, 15.8, 1.8, 'hipped', 146)
    add(box(-20.6, 15.0, -43.0, -36.5), 14.0, 15.8, 1.8, 'hipped', 326)
    add(box(-11.3, 13.9, -18.6, -11.2), 14.0, 17.4, 2.6, 'gabled', 146)
    add(box(-0.6, 6.8, -30.0, 0.5), 14.0, 17.4, 2.6, 'gabled', 56)
    # The apses: the great one in the middle, two and two beside it, and the low chapels at the ends.
    add(ring([(13.9, -9.6), (17.6, -10.2), (20.0, -13.0), (20.7, -16.2), (20.4, -20.0), (18.4, -23.4), (14.4, -24.0)]), 0, 17.0, 3.4, 'dome')
    for a, o in ((15.2, -26.0), (15.0, -8.6)):
        add(octa(a, o, 3.0), 0, 12.8, 1.8, 'dome')
    for a, o in ((14.4, -29.6), (14.8, -4.6)):
        add(octa(a, o, 2.8), 0, 12.4, 1.8, 'dome')
    for a, o in ((14.6, -33.4), (15.6, 0.2), (16.3, 7.4)):
        add(octa(a, o, 2.9), 0, 5.6, 2.0, 'dome')
    # The great buttress at the south-east corner, and the sloping ones along both sides.
    add(box(14.8, 20.9, 10.9, 16.8), 0, 3.4)
    add(box(15.2, 20.4, 11.3, 16.3), 3.4, 12.8, 2.2, 'hipped', 56)
    for a0, a1 in ((-9.2, -6.4), (4.2, 6.8)):
        add(box(a0, a1, 14.4, 17.8), 0, 11.0, 3.0, 'skillion', 146)
    for a0, a1 in ((-21.5, -18.8), (-8.8, -6.6), (-0.4, 1.9), (8.7, 11.2), (13.5, 16.1)):
        add(box(a0, a1, -45.4, -42.8), 0, 11.0, 3.0, 'skillion', 326)
    # The small gables that stand on the walls.
    for a0, a1, o0, o1 in ((8.6, 13.4, 13.4, 14.6), (9.0, 13.8, -43.9, -42.7)):
        add(box(a0, a1, o0, o1), 14.0, 17.4, 1.2, 'gabled', 56)

    # The six green towers of the outer blocks: drum, bell-shaped roof, gilded lantern.
    for a, o in ((-13.2, -30.2), (-1.3, -36.0), (9.9, -29.7), (9.0, 1.4), (-0.5, 7.4), (-13.1, 2.4)):
        add(octa(a, o, 5.0), 14.0, 20.5)
        add(octa(a, o, 5.6), 20.5, 25.0, 4.2, 'dome')
        add(octa(a, o, 2.6), 24.2, 26.6, 2.2, 'cone')
        add(s.circle(a, o, 1.1, 10), 25.6, 28.0)
        add(s.circle(a, o, 1.5, 12), 28.0, 31.4, 3.2, 'onion')
    # The four middle-sized domes round the great one, with their pointed caps, and four little ones without lanterns.
    for a, o in ((10.0, -21.8), (10.0, -7.6), (-4.8, -21.4), (-4.3, -7.8)):
        add(octa(a, o, 3.2), 14.0, 19.0)
        add(octa(a, o, 3.6), 19.0, 22.2, 3.0, 'dome')
        add(s.circle(a, o, 1.2, 10), 21.8, 27.0, 3.6, 'cone')
    for a, o in ((13.0, -25.4), (13.2, -4.6), (-7.6, -27.0), (-7.8, -1.4)):
        add(octa(a, o, 2.2), 14.0, 17.4, 1.8, 'dome')
    # The great gilded dome.
    ga, go = 3.1, -15.2
    add(octa(ga, go, 6.0), 14.0, 27.1)
    add(octa(ga, go, 6.6), 27.1, 33.0, 5.2, 'dome')
    add(octa(ga, go, 3.0), 32.0, 34.6, 2.4, 'cone')
    add(s.circle(ga, go, 1.4, 12), 33.4, 36.4)
    add(s.circle(ga, go, 1.9, 14), 36.4, 39.4, 2.8, 'onion')
    add(box(ga - .15, ga + .15, go - .15, go + .15), 39.0, 41.3)

    # The bell tower: four tiers, each narrower, the two upper ones with cut corners, under a gilded dome.
    ta, to = 55.4, 28.8

    def cut(a, o, c):
        return ring([(ta + x, to + y) for x, y in ((-a, -o + c), (-a + c, -o), (a - c, -o), (a, -o + c), (a, o - c), (a - c, o), (-a + c, o), (-a, o - c))])
    add(cut(9.0, 10.5, 0.8), 0, 13.2)
    add(cut(9.6, 11.1, 0.8), 13.2, 14.0)
    add(cut(8.0, 9.2, 1.4), 14.0, 29.2)
    add(cut(8.6, 9.8, 1.4), 29.2, 30.0)
    add(cut(7.0, 8.0, 2.6), 30.0, 40.3)
    add(cut(7.5, 8.5, 2.8), 40.3, 41.0)
    add(cut(6.2, 7.0, 2.8), 41.0, 51.2)
    add(cut(6.9, 7.7, 3.0), 51.2, 52.0)
    add(cut(6.6, 7.2, 3.0), 52.0, 59.4, 6.8, 'dome')
    add(s.circle(ta, to, 3.2, 12), 58.0, 62.6, 4.2, 'cone')
    add(s.circle(ta, to, 1.7, 12), 60.8, 65.6)
    add(s.circle(ta, to, 2.2, 14), 65.6, 70.6, 4.6, 'onion')
    add(box(ta - .2, ta + .2, to - .2, to + .2), 70.0, 76.0)

    # The refectory church: the nave with its west gable, the lower east end under a drum and dome, the low south annex.
    add(box(0.9, 24.3, 42.9, 57.9), 0, 14.5, 5.0, 'gabled', 146)
    add(box(0.5, 1.5, 45.0, 56.0), 9.5, 17.2, 3.0, 'gabled', 146)
    add(box(22.0, 31.4, 46.7, 64.0), 0, 10.5, 2.5, 'hipped', 56)
    add(octa(26.4, 54.0, 3.8), 9.5, 14.4)
    add(octa(26.4, 54.0, 4.2), 14.4, 18.0, 3.4, 'dome')
    add(s.circle(26.4, 54.0, 1.4, 12), 17.6, 22.6, 3.6, 'onion')
    add(ring([(-3.0, 57.8), (22.0, 57.8), (22.0, 66.6), (14.7, 66.6), (14.6, 71.6), (-3.1, 71.5)]), 0, 9.6, 4.4, 'gabled', 146)
    add(box(-2.4, 5.4, 56.6, 64.0), 0, 8.4)
    add(octa(1.5, 60.4, 4.0), 8.4, 11.4, 3.0, 'dome')
    add(s.circle(1.5, 60.4, 0.9, 10), 11.0, 15.0, 2.4, 'cone')

    # The Metropolitan's house: two storeys under a tall roof, the round corners with their own caps, the middle gable.
    add(ring([(-85.1, -26.7), (-94.5, -21.4), (-94.6, -4.9), (-85.2, 0.1), (-85.3, 5.6), (-69.4, 5.6), (-69.4, -32.8), (-77.6, -32.9), (-85.0, -32.9)]), 0, 14.0, 5.5, 'hipped', 56)
    add(box(-85.0, -77.6, -40.3, -32.9), 0, 11.5, 3.5, 'hipped', 326)
    add(box(-98.6, -76.2, 5.5, 13.0), 0, 11.5, 3.5, 'hipped', 146)
    for o in (-28.4, 2.2):
        add(octa(-70.2, o, 4.6), 0, 8.8)
        add(octa(-70.2, o, 4.4), 8.8, 14.0, 4.4, 'mansard')
    add(box(-70.4, -69.2, -19.0, -8.0), 8.0, 17.5, 4.5, 'gabled', 146)

    # The brothers' house, the consistory, the seminary with its three fronts, the cells and the southern gate tower.
    add(box(-87.4, -73.0, -110.5, -52.2), 0, 11.0, 4.5, 'hipped', 56)
    add(ring([(-45.4, 55.0), (-28.0, 86.0), (-14.8, 78.5), (-32.1, 47.6)]), 0, 11.0, 4.0, 'hipped', 87)
    add(box(-56.0, 51.3, -120.0, -109.4), 0, 14.0, 4.0, 'hipped', 146)
    add(box(-56.0, -45.5, -126.5, -110.6), 0, 14.5, 4.0, 'hipped', 56)
    add(box(43.1, 51.3, -124.9, -108.8), 0, 14.5, 4.0, 'hipped', 56)
    add(box(-25.5, 30.4, -130.5, -120.0), 0, 12.0)
    for a in (-30.4, 26.6):
        add(box(a - 4.9, a + 4.9, -113.0, -102.6), 0, 14.5, 4.0, 'hipped', 56)
    add(ring([(69.1, 82.1), (60.2, 90.4), (21.1, 112.6), (14.2, 111.9), (11.3, 106.0), (58.1, 83.6), (63.2, 77.4), (70.5, 77.6)]), 0, 5.0)
    add(ring([(0.6, 107.7), (11.3, 106.0 - 2.9), (14.2, 111.9), (4.9, 116.5)]), 0, 11.0)
    add(ring([(2.6, 108.6), (10.4, 104.9), (12.4, 110.8), (5.4, 114.4)]), 11.0, 21.0, 4.5, 'pyramidal')

    outline = [
        ring([(-21.5, -43.1), (-20.9, -23.2), (-20.4, -11.8), (-20.0, 2.4), (-19.5, 15.3), (14.9, 14.1), (15.3, 16.8), (20.8, 16.7), (20.7, 11.2),
              (18.6, -0.2), (18.6, -10.3), (20.9, -16.1), (20.7, -23.2), (17.5, -28.8), (17.0, -33.7), (18.8, -44.2)]),
        ring([(46.2, 18.0), (46.0, 39.3), (64.2, 39.4), (64.8, 18.6)]),
        ring([(0.9, 42.8), (0.8, 57.9), (-3.0, 57.8), (-3.1, 71.5), (14.6, 71.6), (14.7, 66.6), (24.2, 66.7), (24.2, 64.0), (31.4, 64.0), (31.5, 46.7), (24.3, 46.7), (24.3, 43.0)]),
        ring([(-85.1, -40.3), (-85.0, -26.7), (-94.5, -21.4), (-94.6, -4.9), (-85.2, 0.1), (-85.3, 5.5), (-98.5, 5.5), (-98.6, 12.8), (-76.2, 13.0), (-76.1, 6.0),
              (-68.6, 6.1), (-66.4, 2.5), (-69.4, -1.2), (-69.3, -24.3), (-66.0, -28.4), (-68.4, -32.8), (-77.6, -32.9), (-77.5, -40.2)]),
        box(-87.4, -73.0, -110.5, -52.2),
        ring([(-45.4, 55.0), (-28.0, 86.0), (-14.8, 78.5), (-32.1, 47.6)]),
        ring([(-56.0, -126.6), (-45.5, -126.4), (-45.6, -119.8), (-25.6, -119.6), (-25.4, -130.9), (30.4, -130.1), (30.3, -120.6), (43.1, -120.4), (43.1, -125.0),
              (51.4, -124.9), (51.1, -108.8), (31.6, -109.1), (31.5, -102.6), (21.7, -102.6), (21.8, -109.1), (-25.6, -109.8), (-25.6, -102.6), (-35.4, -102.6), (-35.3, -110.5), (-56.3, -110.8)]),
        ring([(69.1, 82.1), (60.2, 90.4), (21.1, 112.6), (14.2, 111.9), (4.9, 116.5), (0.6, 107.7), (11.3, 103.1), (58.1, 83.6), (63.2, 77.4), (70.5, 77.6)]),
    ]
    # The apses under the domes: the gilded one in the middle, two green ones on each side.
    mark = ['.....#.....',
            '.....#.....',
            '.#..###..#.',
            '.#..###..#.',
            '###..#..###',
            '###.###.###',
            '.#.#####.#.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Over the square, from the north-east: the apses, the domes behind them and the bell tower to the left.
    return {'o': outline, 'p': p, 'v': 236, 'g': mark}
