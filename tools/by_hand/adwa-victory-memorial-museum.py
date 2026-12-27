"""Adwa Victory Memorial Museum, Addis Ababa (architect Eskender Wubetu; opened 11 February 2024).

The whole memorial block at Piassa is drawn, from the drum on its north terrace to the rounded south-east end: it is one
complex round one raised plaza. OpenStreetMap names the museum on the northern buildings only and maps the southern ones
beside it as a building of six levels. The square with the column across the road, and the tower next to it, are left out.
From a press aerial from the south-west (Fana), photographs of the north terrace, of the western steps and of the rounded
end by night on a city page, and Esri World Imagery, from which every plan position is read (the outlines are
OpenStreetMap's where it has them). The published figures are eleven blocks and five floors, no height. The ground falls to
the south; it is drawn level, at the foot of the western steps. All heights are estimates, from the storeys counted in the
photographs and people on the terraces: plaza 7 m, garden roofs about 15 m, the halls 19 to 22 m.
Points are read as pixels of the imagery, 4.667 to the metre, its middle at 9.0342, 38.7526; the frame is north-up.
"""


def draw(h):
    s = h.site(0, 9.0342, 38.7526)
    p = []

    def m(q):
        return [((700 - y) / 4.667, (x - 700) / 4.667) for x, y in q]

    def add(q, z0, z1, roof=0, shape=''):
        p.append(h.part(s.ring(m(q)), z0, z1, roof, shape))

    def mix(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    # The north terrace, the drum-shaped skylight on it, and the curved steps up to the garden roofs.
    terrace = [(517, 337), (560, 246), (544, 236), (587, 149), (656, 146), (756, 331), (670, 366), (638, 370), (607, 372), (553, 353)]
    add(terrace, 0, 12.5)
    west, east = [(517, 337), (553, 353), (607, 372), (638, 370), (670, 366), (756, 331)], [(477, 362), (582, 411), (582, 411), (650, 412), (650, 412), (770, 361)]
    for i in range(3):
        a = [mix(u, v, i / 3) for u, v in zip(west, east)]
        b = [mix(u, v, (i + 1) / 3) for u, v in zip(west, east)]
        add(a + b[::-1], 0, 13.3 + 0.8 * i)
    for r, z0, z1 in ((9, 12.5, 13.8), (8, 13.8, 15), (7, 15, 16)):
        p.append(h.part(s.circle(94.2, -16, r, 28), z0, z1))
    # The northern buildings: garden roofs with skylights round the great hall.
    add([(322, 682), (477, 362), (582, 411), (650, 412), (770, 361), (930, 667), (845, 712), (800, 700), (470, 720), (415, 723)], 0, 15.5)
    for q in ([(470, 480), (500, 430), (540, 430), (505, 493)], [(555, 445), (585, 450), (535, 540), (515, 530)],
              [(445, 530), (478, 525), (440, 630), (405, 625)], [(495, 545), (515, 560), (480, 640), (455, 635)],
              [(680, 455), (705, 445), (805, 600), (780, 615)]):
        add(q, 15.5, 16.4)
    # The great hall: its glass front set back under a roof that runs out to a point over the plaza, on tall columns.
    add([(578, 478), (684, 476), (808, 700), (760, 735), (640, 765), (500, 735), (462, 700)], 0, 20.5)
    add([(578, 478), (684, 476), (825, 712), (640, 830), (448, 735)], 20.5, 22)
    add([(588, 492), (674, 490), (790, 695), (640, 745), (486, 700)], 22, 22.9)
    for a, b in (((455, 738), (640, 826)), ((640, 826), (818, 716))):
        for i in range(7):
            x, y = mix(a, b, (i + 0.3) / 7)
            y -= 6
            add([(x - 3, y - 3), (x + 3, y - 3), (x + 3, y + 3), (x - 3, y + 3)], 7, 20.5)
    # The raised plaza, its western steps down to the street, and the footbridge over the road to the city hall.
    add([(322, 682), (415, 723), (640, 830), (845, 712), (890, 850), (868, 1078), (555, 900), (370, 1025), (315, 880), (245, 850), (300, 735)], 0, 7)
    ti, to = [(318, 884), (375, 1025)], [(185, 960), (250, 1112)]
    for i in range(6):
        a, b = [mix(u, v, i / 6) for u, v in zip(ti, to)], [mix(u, v, (i + 1) / 6) for u, v in zip(ti, to)]
        add([a[0], b[0], b[1], a[1]], 0, 6.2 - i * 1.05)
    add([(322, 682), (400, 717), (385, 752), (307, 716)], 7, 10.5)
    add([(145, 598), (328, 684), (323, 697), (142, 611)], 9.3, 10.6)
    # The southern hall, its long roof above lower ranges; the front to the street climbs from the steps to the east.
    add([(560, 925), (842, 1070), (782, 1197), (495, 1060)], 0, 20)
    add([(530, 885), (555, 895), (880, 1078), (842, 1090), (550, 930)], 0, 12.5)
    add([(345, 992), (532, 887), (556, 930), (496, 1060), (372, 1030)], 0, 9.5)
    gi, go = [(370, 1028), (786, 1200)], [(335, 1115), (772, 1240)]
    for i in range(7):
        a, b = [mix(gi[0], gi[1], t) for t in (i / 7, (i + 1) / 7)], [mix(go[0], go[1], t) for t in (i / 7, (i + 1) / 7)]
        add([a[0], a[1], b[1], b[0]], 0, 6.5 + 1.5 * i)
    add([(842, 1070), (884, 1080), (858, 1218), (782, 1197)], 0, 13)
    # The eastern range and its rounded end, round a sunk terrace; the hall on the street and the plant roof behind it.
    outer = [(890, 735), (1032, 798), (1112, 958), (1155, 1055), (1150, 1095), (1235, 1190), (1246, 1235), (1225, 1290), (1180, 1330),
             (1120, 1343), (1040, 1325), (850, 1268), (856, 1215), (884, 1080), (895, 850)]
    court = [(1010, 1045), (1040, 1050), (1110, 1160), (1130, 1225), (1060, 1260), (955, 1185), (975, 1090)]
    p.append([[s.ring(m(outer)), s.ring(m(court))], 0, 15, 0, '', None, 0])
    add(court, 0, 9)
    add([(940, 852), (1030, 802), (1112, 958), (1015, 1002)], 15, 19.5)
    add([(1015, 1002), (1112, 958), (1148, 1050), (1088, 1088)], 15, 17)
    add([(1140, 1105), (1232, 1192), (1240, 1235), (1220, 1285), (1178, 1322), (1120, 1335), (1045, 1318), (1048, 1306),
         (1120, 1322), (1170, 1310), (1210, 1278), (1228, 1235), (1220, 1197), (1132, 1113)], 15, 16.2)
    o = [s.ring(m([(587, 149), (656, 146), (930, 667), (1032, 798), (1155, 1055), (1150, 1095), (1235, 1190), (1246, 1235), (1225, 1290),
                   (1180, 1330), (1120, 1343), (1040, 1325), (850, 1268), (772, 1240), (335, 1115), (250, 1112), (185, 960), (315, 880),
                   (245, 850), (322, 682), (477, 362), (517, 337), (544, 236)]))]
    # The great hall's roof running out over its tall columns, above the plaza and the steps.
    mark = ['.........##',
            '.....######',
            '.##########',
            '######.#.#.',
            '#.#.#..#.#.',
            '#.#.#..#.#.',
            '#.#.#..#.#.',
            '###########',
            '.##########',
            '..#########']
    return {'o': o, 'p': p, 'v': 40, 'g': mark}
