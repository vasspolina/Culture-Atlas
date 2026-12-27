"""Palacio Baburizza, Museo de Bellas Artes de Valparaiso: a 1916 villa of steep green roofs round a witch-hat tower.

Architects Arnaldo Barison and Renato Schiavon, 1916; restored, with a new entrance pavilion in the garden, by Mario Perez de
Arce Arquitectos (ArchDaily, 2015). Measured from that office's plan of the main floor and its two elevations, from the north-east
and the north-west, each with a scale bar, published there: heights are above the Paseo Yugoslavo (spire 24.8 m, main ridges
15.1 m, the gable on the plaza 16.2 m). The place is a compromise good to about 4 m: on this hill the street map lies 3 to 9 m
north-west of Esri's aerial picture, and the plan is set between the two so that it clears the mapped street and paths.
OpenStreetMap's outline takes in the garden as well as the house, so it is not used.
Estimated: how far the roofs run behind what the elevations show, and the south-west front on the plaza, known from
photographs only. The plaza rises to the south-west and the drawing stands on level ground.

Q(x, y) turns a point of the published plan (21 pixels to the metre, y down) into `along`, south-east, and `out`, south-west.
"""


def draw(h):
    s = h.site(135, -33.040293, -71.628733)
    Q = lambda x, y: (-26 + (y - 658) / 21, 11.0 - (x - 778) / 21)
    R = lambda pts: s.ring([Q(*q) for q in pts])
    B = lambda x0, x1, y0, y1: R([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    p = []

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    def roof(ring, base, top, rise, shape, fall=None):
        p.append([[ring], base, top, rise, shape, fall, 0])

    # The front wing on the plaza: walls, the steep slope to the plaza, and the low ridge clipped at its north-east end.
    front = [(612, 1155), (990, 1155), (990, 1352), (955, 1386), (612, 1330)]
    flat(R(front), 9.5)
    roof(R([(612, 1284), (972, 1339), (972, 1388), (612, 1332)]), 9.5, 13.2, 3.7, 'skillion', 143.7)
    flat(R([(612, 1218), (985, 1218), (985, 1341), (612, 1284)]), 13.2, 9.5)
    roof(R([(700, 1218), (990, 1218), (990, 1330), (700, 1310)]), 13.2, 15.1, 1.9, 'half-hipped', 135)
    # The long slope over the porch, its two columns, and the little balcony window in it.
    roof(B(895, 990, 1106, 1218), 6.0, 13.2, 7.0, 'skillion', 315)
    for x in (925, 970):
        flat(B(x - 9, x + 9, 1120, 1138), 6.0)
    roof(B(917, 967, 1098, 1165), 6.3, 10.6, 0.8, 'round', 45)
    # The bay at the east corner and the chimney on the plaza side.
    flat(R([(960, 1338), (1000, 1338), (1002, 1362), (966, 1398), (948, 1392)]), 10.0, 5.6)
    roof(R([(955, 1334), (1004, 1334), (1006, 1364), (968, 1402), (944, 1396)]), 10.0, 12.2, 2.2, 'pyramidal')
    flat(R([(868, 1366), (893, 1370), (889, 1396), (864, 1392)]), 13.7)
    # The gable on the plaza, with its finial.
    roof(R([(615, 1205), (780, 1205), (780, 1360), (615, 1335)]), 9.5, 16.2, 5.2, 'gabled', 45)
    flat(B(690, 704, 1332, 1348), 18.1, 15.6)
    # The garden wing: gable to the north-west, steep below and low above.
    flat(B(700, 892, 1022, 1218), 9.6)
    roof(B(848, 901, 1012, 1218), 9.6, 13.6, 4.0, 'skillion', 45)
    roof(B(690, 739, 1012, 1110), 9.6, 13.6, 4.0, 'skillion', 225)
    flat(B(739, 848, 1012, 1218), 13.6, 9.6)
    roof(B(739, 848, 1006, 1265), 13.6, 15.1, 1.5, 'gabled', 45)
    roof(B(612, 739, 1100, 1218), 9.6, 13.4, 2.6, 'skillion', 225)
    # The tall roof vent.
    roof(B(717, 761, 1048, 1092), 9.6, 17.4, 0.9, 'pyramidal')
    # The rooms with flat roofs along the garden, a terrace over them.
    flat(R([(425, 835), (645, 835), (645, 866), (782, 866), (782, 1100), (425, 1100)]), 7.6)
    flat(B(612, 720, 1090, 1240), 9.6)
    # The rear wing, its gable to the garden, and the raised part of its roof.
    flat(B(422, 612, 858, 1255), 10.5)
    roof(B(412, 622, 846, 1215), 10.5, 14.9, 4.4, 'gabled', 45)
    roof(B(446, 568, 1055, 1190), 12.4, 16.2, 2.6, 'hipped')
    # The balcony over the doors on the plaza, and the small turret at the south corner.
    flat(R([(397, 1200), (612, 1200), (612, 1331), (397, 1301)]), 7.6)
    flat(B(394, 426, 1236, 1268), 10.9, 7.6)
    roof(s.circle(*Q(410, 1252), 0.8, 12), 10.9, 12.6, 1.7, 'onion')
    # The tower: round shaft, skirt roof, open lantern, and the tall bell-shaped cone with its spike.
    c = Q(555, 1262)
    flat(s.circle(*c, 2.0, 20), 14.7)
    roof(s.circle(*c, 3.1, 20), 14.6, 15.4, 0.7, 'cone')
    flat(s.circle(*c, 1.5, 16), 16.6, 15.2)
    for r, z0, z1 in ((2.6, 16.6, 16.9), (1.9, 16.9, 17.3), (1.45, 17.3, 18.4), (1.25, 18.4, 19.6), (1.0, 19.6, 20.7), (0.75, 20.7, 21.7)):
        flat(s.circle(*c, r, 20), z1, z0)
    roof(s.circle(*c, 0.5, 12), 21.7, 24.8, 3.1, 'cone')
    # The coach house, now the cafe, and the passage to it.
    coach = [(165, 1003), (172, 845), (226, 810), (290, 810), (338, 848), (338, 1003)]
    flat(B(338, 422, 876, 1003), 6.2)
    flat(R(coach), 6.5)
    roof(R([(155, 1010), (163, 838), (223, 800), (293, 800), (347, 842), (347, 1010)]), 6.4, 7.8, 1.3, 'pyramidal')
    # The entrance pavilion of the restoration, glass under a sloping slatted roof.
    hut = B(838, 995, 385, 535)
    flat(hut, 3.3)
    roof(B(830, 1003, 377, 543), 3.3, 3.9, 0.5, 'skillion', 225)
    house = [(990, 1090), (990, 1352), (955, 1386), (612, 1331), (397, 1301), (418, 1003), (165, 1003), (172, 845), (226, 810),
             (290, 810), (338, 848), (425, 835), (645, 835), (645, 866), (782, 866), (782, 1022), (892, 1022), (892, 1090)]
    mark = ['...#.......',
            '...#.......',
            '..###......',
            '..###..#...',
            '.#####.##..',
            '..###.#####',
            '..#########',
            '###########',
            '###.##.####',
            '###########',
            '#.##.##.#.#']
    # Seen from the plaza at its east corner.
    return {'o': [R(house), hut], 'p': p, 'v': 290, 'g': mark}
