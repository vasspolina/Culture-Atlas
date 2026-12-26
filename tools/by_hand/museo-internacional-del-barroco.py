"""Museo Internacional del Barroco, Puebla (Toyo Ito & Associates, 2016).

Traced from the architect's site plan and elevations (published by designboom) and checked on the Esri aerial, which the
plan fits, and on photographs from the lake, from the entrance and in the patio. The plan was laid on OpenStreetMap's
outline: its corners agree within about two metres. Measured on the elevations against their scale: walls 15.5 m, the
risen corners of the walls 19.4 m, the low walls 9.4 m, the upper floor 8.2 m. Estimated: which wall ends rise and how far
between, and the glazed strips' heights. The walls really lean and twist; here they stand upright.
Points are read off the plan in its own cells, 0.106 m each: x runs along the plan's top edge (toward the
west-southwest), y down it (toward the north-northwest).
"""
import math


def draw(h):
    s = h.site(0, 19.018731, -98.246437)
    part = h.part

    def m(x, y):
        a, b = (x - 100) * 0.106, (y - 225) * 0.106
        return (-16.4 - 0.483 * a + 0.876 * b, 84.4 - 0.876 * a - 0.483 * b)    # north, east

    def cell(*pts):
        """A room's outline; a third number rounds that corner."""
        out = []
        for i, q in enumerate(pts):
            if len(q) == 2:
                out.append(q)
                continue
            a, b = pts[i - 1], pts[(i + 1) % len(pts)]
            la, lb = math.hypot(a[0] - q[0], a[1] - q[1]), math.hypot(b[0] - q[0], b[1] - q[1])
            f = [(q[0] + (a[0] - q[0]) * q[2] / la, q[1] + (a[1] - q[1]) * q[2] / la), (q[0] + (b[0] - q[0]) * q[2] / lb, q[1] + (b[1] - q[1]) * q[2] / lb)]
            for k in range(5):
                t = k / 4
                out.append(tuple((1 - t) ** 2 * f[0][j] + 2 * t * (1 - t) * q[j] + t * t * f[1][j] for j in (0, 1)))
        return s.ring([m(*q) for q in out])

    W = 15.5
    p = []
    rooms = [
        # the plain stores and workshops on the car park side
        (W, cell((100, 225), (345, 225), (358, 612), (100, 602))),
        (W, cell((170, 612), (390, 630), (375, 760), (345, 790), (385, 835), (372, 955), (355, 1005), (170, 975), (185, 1045), (130, 1040, 25))),
        # along the lake: three rooms, two of them behind a lower wall with a glazed upper floor
        (W, cell((345, 188), (578, 188, 25), (560, 365, 25), (345, 362))),
        (9.4, cell((580, 162), (800, 180), (795, 234), (579, 210))),
        (13.6, cell((579, 210), (795, 234), (782, 350, 40), (585, 325, 25))),
        (9.4, cell((808, 155), (1030, 175), (1026, 222), (806, 197))),
        (13.6, cell((806, 197), (1026, 222), (1000, 408, 45), (815, 370, 45))),
        # the east side of the patio
        (W, cell((378, 365), (590, 382, 25), (562, 600), (358, 588))),
        (W, cell((395, 592), (625, 622), (588, 815, 30), (385, 775))),
        # the middle row
        (W, cell((425, 785), (622, 818, 25), (592, 1003, 20), (410, 962), (385, 935), (392, 830))),
        (W, cell((612, 775, 25), (810, 830, 25), (772, 985, 50), (588, 990, 20))),
        (W, cell((830, 778, 35), (965, 810), (1018, 790, 25), (955, 1018, 50), (795, 960, 35))),
        # the lake front's two tall rooms
        (W, cell((1045, 555), (1238, 605), (1188, 760, 45), (1000, 775), (975, 735))),
        (W, cell((1012, 765, 25), (1180, 808, 45), (1215, 855), (1162, 1005, 40), (980, 960, 45))),
        # the entrance front
        (W, cell((182, 1010, 25), (400, 1028), (368, 1240), (165, 1195))),
        (W, cell((408, 985), (614, 1015), (580, 1195, 40), (515, 1198), (430, 1175), (375, 1190))),
        (8.2, cell((610, 990), (785, 1035, 40), (735, 1238), (650, 1200), (590, 1130))),
        (W, cell((795, 1010, 40), (978, 1055, 40), (922, 1240), (750, 1182))),
        # two roof terraces behind low walls
        (9.4, cell((1008, 1015, 40), (1170, 1070, 45), (1205, 1110), (1110, 1290), (935, 1222))),
        (9.4, cell((1022, 320), (1212, 368, 45), (1195, 575), (985, 520))),
        (12.0, cell((1022, 430), (1085, 505), (1205, 572), (985, 520))),
    ]
    for top, ring in rooms:
        p.append(part(ring, 0, top))

    def wall(tip, *line, start=W):
        """A free wall that climbs along its line to a point: a low half and a steep half, each with a sloped top."""
        n = len(line) - 1
        mid = n // 2
        for lo, hi, z0, z1 in ((0, mid, start, start + (tip - start) * 0.25), (mid, n, start + (tip - start) * 0.25, tip)):
            run = line[lo:hi + 1]
            left, right = [], []
            for i, (x, y) in enumerate(run):
                a, b = run[max(i - 1, 0)], run[min(i + 1, len(run) - 1)]
                d = math.hypot(b[0] - a[0], b[1] - a[1])
                left.append((x - (b[1] - a[1]) / d * 4, y + (b[0] - a[0]) / d * 4))
                right.append((x + (b[1] - a[1]) / d * 4, y - (b[0] - a[0]) / d * 4))
            a, b = m(*run[-1]), m(*run[0])
            q = part(s.ring([m(*c) for c in left + right[::-1]]), 0, round(z1, 1), round(z1 - z0, 1), 'skillion')
            q[5] = round(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 360)
            p.append(q)

    wall(19.4, (1165, 1005), (1195, 925), (1222, 850), (1250, 822), (1295, 816))
    wall(19.4, (1110, 1290), (1162, 1185), (1205, 1085), (1225, 1055), (1252, 1050))
    wall(17.4, (1192, 545), (1218, 460), (1240, 385), (1257, 363), (1285, 360), start=12.0)
    wall(17.4, (1185, 735), (1205, 680), (1235, 600), (1248, 562), (1236, 530))
    wall(19.4, (440, 1172), (500, 1190), (555, 1225), (567, 1250), (542, 1292))
    wall(19.4, (785, 1070), (762, 1140), (738, 1210), (748, 1235), (772, 1222))
    wall(17.4, (185, 1200), (280, 1222), (370, 1242), (395, 1238), (405, 1218))
    wall(19.4, (965, 808), (900, 795), (850, 765), (835, 735), (832, 712))
    wall(17.4, (1030, 325), (1012, 400), (990, 490), (972, 560), (960, 602))
    wall(17.4, (640, 360), (720, 374), (790, 385), (818, 402), (822, 428))
    wall(17.4, (590, 770), (603, 690), (612, 620), (622, 590), (642, 582))
    o = [(29.2, 69.0), (7.0, 63.6), (7.5, 57.1), (-3.9, 54.6), (-10.4, 55.6), (-13.2, 46.2), (-25.7, 44.8), (-27.0, 38.0), (-46.0, 34.9),
         (-45.5, 30.2), (-63.1, 30.2), (-61.3, 3.8), (-52.1, 4.7), (-50.9, -18.6), (-41.7, -17.5), (-38.1, -43.5), (-32.8, -42.0),
         (-29.3, -61.2), (-6.9, -55.1), (1.6, -69.9), (29.4, -57.7), (28.8, -54.9), (44.6, -46.3), (43.8, -43.4), (66.2, -30.7),
         (65.7, -26.8), (84.4, -16.4), (65.2, 18.4), (58.9, 16.3), (42.1, 55.9), (35.8, 54.0)]
    mark = ['...#.......',
            '...#....#..',
            '#..##..##.#',
            '##.##.#####',
            '##.########',
            '##.########',
            '##.########',
            '###########',
            '...........',
            '###########']
    # Over the lake from the southwest, the side in the photographs: the tall wall left of the middle.
    return {'o': [s.ring([(n, e) for e, n in o])], 'p': p, 'v': 40, 'g': mark}
