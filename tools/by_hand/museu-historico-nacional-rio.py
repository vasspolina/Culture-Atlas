"""Museu Historico Nacional, Praca Marechal Ancora, Rio de Janeiro: the white, tile-roofed ranges round several courts that
grew out of the fort of Santiago, the Casa do Trem and the War Arsenal, a museum since 1922.

The plan is read off satellite imagery (0.22 m a pixel; OpenStreetMap's site, courts and the one range it maps lie exactly on
it), so positions are measured. No height is published or mapped: they are counted from photographs: three storeys, 13.5 m
to the eaves, round the two big courts and at the east end (the gable stands 9.6 m over a terrace 3.5 m high, taking its
door as 2.8 m); two storeys, about 7 to 8.5 m, along the avenue; 12 m for the north-west building's pavilions. Allow
1.5 m on each. The octagonal corner turret and the east gable come from two photographs each. The heights of the
low roofs in the middle of the north side, which no photograph shows clearly, are guesses. The ground is drawn level.

Points are pixels of an enlarged satellite crop, 0.088 m each: x runs east, y south.
"""
import math


def draw(h):
    s = h.site(90, -22.905908, -43.169522)
    part = h.part

    def m(x, y):
        return (x * 0.4 - 270) * 0.22, (y * 0.4 - 230) * 0.22

    def q(*pts):
        return s.ring([m(x, y) for x, y in pts])

    def wing(eave, rise, *c):
        """A tiled range on four corners; the ridge follows its longer side."""
        a = ((c[1][0] - c[0][0]) + (c[2][0] - c[3][0]), (c[1][1] - c[0][1]) + (c[2][1] - c[3][1]))
        b = ((c[2][0] - c[1][0]) + (c[3][0] - c[0][0]), (c[2][1] - c[1][1]) + (c[3][1] - c[0][1]))
        x, y = a if math.hypot(*a) >= math.hypot(*b) else b
        ridge = math.degrees(math.atan2(x, -y))
        return [[q(*c)], 0, eave + rise, rise, 'hipped', round((ridge + 90) % 180, 1), 0]

    H = 13.5
    p = [
        # Round the court of the cannons.
        wing(H, 2.4, (95, 325), (195, 330), (150, 805), (50, 790)),
        wing(H, 2.4, (190, 292), (548, 362), (522, 480), (183, 400)),
        wing(H, 2.4, (150, 798), (482, 810), (478, 907), (130, 900)),
        wing(H, 2.8, (520, 470), (640, 560), (585, 1010), (475, 1005)),
        # Round the three-cornered court.
        wing(H, 2.8, (560, 985), (1310, 970), (1338, 1110), (550, 1115)),
        wing(H, 2.8, (590, 580), (1185, 762), (1238, 895), (612, 690)),
        wing(H, 2.8, (1195, 610), (1325, 657), (1240, 895), (1140, 760)),
        wing(H, 2.4, (1330, 935), (1400, 950), (1410, 1106), (1325, 1110)),
        # The north-east corner: a tall block, and the low range on the avenue before it.
        wing(H, 2.4, (1200, 530), (1430, 610), (1385, 695), (1160, 622)),
        wing(7.2, 2.4, (1182, 440), (1470, 522), (1430, 612), (1160, 535)),
        wing(7.2, 2.0, (1148, 398), (1200, 440), (1165, 610), (1085, 590)),
        # South of the garden, and the block west of it.
        wing(7.2, 2.4, (808, 470), (1092, 560), (1068, 682), (785, 590)),
        wing(8.0, 2.0, (572, 187), (865, 290), (838, 372), (556, 285)),
        wing(8.0, 2.0, (770, 330), (862, 295), (810, 472), (690, 535)),
        wing(9.6, 1.6, (560, 298), (728, 355), (692, 432), (556, 380)),
        wing(8.0, 2.0, (545, 372), (702, 430), (655, 562), (525, 475)),
        # The north-west building: two pavilions, the range behind, the lower front with its portal between them.
        wing(12.0, 2.2, (112, 48), (182, 74), (152, 235), (92, 218)),
        wing(12.0, 2.2, (400, 130), (497, 165), (475, 345), (382, 315)),
        wing(12.0, 2.2, (138, 165), (412, 240), (470, 345), (100, 226)),
        wing(8.5, 2.0, (178, 74), (402, 142), (408, 242), (150, 170)),
        part(q((92, 220), (196, 248), (190, 322), (90, 322)), 0, 10.0),
        part(q((497, 178), (556, 190), (545, 355), (478, 345)), 0, 5.0),
        part(q((50, 795), (132, 812), (128, 880), (42, 868)), 0, 7.5),
        # The garden's wall to the avenue; the old battery, a terrace.
        part(q((865, 288), (1148, 394), (1143, 408), (860, 302)), 0, 5.0),
        part(q((1325, 660), (1385, 695), (1430, 612), (1512, 540), (1415, 955), (1330, 935), (1240, 895)), 0, 3.5),
    ]
    # The portal in the north front.
    p.append(part(q((262, 96), (304, 109), (300, 121), (258, 108)), 0, 9.6))
    # The gable on the terrace: a slab that rises in a curve between two pinnacles.
    ax, ay, bx, by = 1400, 950, 1410, 1106
    for f0, f1, top in ((0.06, 0.94, 14.0), (0.2, 0.8, 15.2), (0.3, 0.7, 16.3), (0.4, 0.6, 16.9)):
        p.append(part(q((ax + (bx - ax) * f0 - 3, ay + (by - ay) * f0), (ax + (bx - ax) * f0 + 6, ay + (by - ay) * f0),
                        (ax + (bx - ax) * f1 + 6, ay + (by - ay) * f1), (ax + (bx - ax) * f1 - 3, ay + (by - ay) * f1)), 0, top))
    for f in (0.06, 0.94):
        p.append(part(s.circle(*m(ax + (bx - ax) * f, ay + (by - ay) * f), 0.55, 8), 13.5, 16.4, 1.4, 'pyramidal'))
    # Two small gables on the west front.
    for x, y in ((92, 375), (58, 740)):
        p.append(part(q((x - 5, y - 30), (x + 7, y - 30), (x + 4, y + 30), (x - 8, y + 30)), 0, 15.0))
    # The turret at the south-west corner: eight sides, a skirt of tiles, a lantern.
    cx, cy = m(512, 1045)
    p.append(part(s.circle(cx, cy, 4.3, 8), 0, 14.2))
    p.append(part(s.circle(cx, cy, 4.9, 8), 14.2, 17.2, 2.8, 'pyramidal'))
    p.append(part(s.circle(cx, cy, 1.7, 8), 15.5, 20.0))
    p.append(part(s.circle(cx, cy, 2.2, 8), 20.0, 21.8, 1.6, 'pyramidal'))
    outline = [q((112, 48), (497, 178), (572, 187), (1470, 522), (1512, 540), (1410, 1106), (475, 1115), (478, 907),
                 (130, 900), (42, 868), (92, 330))]
    # The curved gable between its pinnacles, over window and door.
    mark = ['....###....',
            '...#####...',
            '#.#######.#',
            '###########',
            '####...####',
            '####...####',
            '###########',
            '###########',
            '####...####',
            '####...####',
            '####...####']
    return {'o': outline, 'p': p, 'v': 228, 'g': mark}
