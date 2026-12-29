"""Ditsong National Museum of Military History, 22 Erlswold Way, Saxonwold, Johannesburg.

Two wartime Bellman aircraft hangars end to end, with a steel lattice canopy bridging the gap between them; a second
lattice canopy and a red-roofed gallery beside them; two red halls; and along the car park the brick library and office
range, with a square entrance tower at its west end and three small turrets on its north side. A run of low canopies
curls round the lawn where the Dakota stands. The Rand Regiments Memorial next door is not part of the museum.

Measured: every outline and ridge, read from Esri World Imagery (OpenStreetMap maps only the site and the library);
the hangars come out 29 m wide, the Bellman span. Estimated: all heights. The hangars take a Bellman hangar's usual
proportions (5.5 m eaves, 8 m ridge); the library and tower (8 and 9 m) are scaled from the entrance photograph; the
rest are judged against these in an oblique aerial view from the east. Seen: the entrance, the lawn side, the oblique
view and from above; not the west side.

Points are pixels of the aerial picture, 0.16 m each, east and south; its middle, (500, 500), is -26.1629, 28.0418. The
ranges run north on a bearing of about 7.
"""


def draw(h):
    s = h.site(0, -26.1629, 28.0418)      # along = north, out = east
    part = h.part
    p = []

    def px(pts):                           # pixels of the aerial, 0.16 m each, its middle at (500, 500)
        return s.ring([((500 - y) * .16, (x - 500) * .16) for x, y in pts])

    def roof(pts, base, top, rise, shape, to=None, across=0):
        p.append([[px(pts)], base, top, rise, shape, to, across])

    def legs(pts, top):
        for x, y in pts:
            p.append(part(s.circle((500 - y) * .16, (x - 500) * .16, .3, 8), 0, top))

    # The two hangars, and the lattice canopy that bridges them, higher than both.
    roof([(253, 150), (437, 170), (413, 402), (222, 385)], 0, 8, 2.5, 'gabled')
    roof([(200, 540), (383, 562), (360, 800), (175, 775)], 0, 8, 2.5, 'gabled')
    c = [(218, 383), (446, 409), (425, 567), (201, 541)]
    roof(c, 7.6, 9.4, 1.2, 'gabled', None, 0)
    legs([(223, 388), (440, 413), (421, 561), (206, 536)], 7.6)
    # The red-roofed gallery east of them, in three lengths, and the lattice canopy beside it.
    roof([(450, 262), (482, 265), (470, 445), (433, 440)], 0, 6, 1.4, 'gabled')
    roof([(445, 445), (488, 450), (472, 562), (430, 556)], 0, 7, 1.8, 'hipped')
    roof([(417, 560), (470, 566), (440, 811), (385, 803)], 0, 6.8, 1.8, 'hipped')
    roof([(490, 455), (592, 465), (560, 817), (443, 804)], 6, 7.4, .9, 'gabled')
    legs([(588, 470), (580, 552), (572, 640), (565, 725), (557, 811)], 6)
    # North of it: the barrel roof and the pale lean-to; the link and the run of canopies that curls round the lawn.
    roof([(512, 385), (603, 392), (598, 461), (511, 454)], 0, 6.8, 1.6, 'round')
    p.append(part(px([(492, 255), (518, 268), (584, 386), (480, 380)]), 0, 5))
    p.append(part(px([(592, 465), (655, 520), (640, 536), (588, 562)]), 4.6, 5.2))
    run = [(646, 528), (682, 588), (738, 634), (770, 700), (806, 742)]
    wide = [(676, 524), (708, 570), (764, 612), (797, 680), (822, 722)]
    for i in range(4):
        p.append(part(px([run[i], wide[i], wide[i + 1], run[i + 1]]), 3.8, 4.6))
    legs([(657, 535), (686, 583), (742, 628), (775, 695), (806, 734)], 3.8)
    roof([(818, 765), (905, 768), (912, 852), (828, 868)], 0, 5.4, 1.6, 'round', None, 1)
    # The two red halls.
    roof([(380, 819), (524, 830), (508, 935), (368, 922)], 0, 8.6, 2.6, 'gabled')
    p.append(part(px([(366, 922), (508, 935), (505, 962), (363, 947)]), 0, 4.6))
    roof([(529, 827), (637, 835), (620, 966), (514, 958)], 0, 8.8, 2.6, 'gabled', None, 1)
    # The west range under its pale blue roof, and its link to the south hangar.
    p.append(part(px([(170, 777), (228, 784), (225, 838), (163, 832)]), 0, 4.4))
    roof([(160, 832), (240, 842), (222, 1021), (140, 1016)], 0, 7, 1.8, 'round')
    # The library range, its three turrets, the barrel shed at its end, and the entrance tower.
    roof([(280, 984), (643, 1037), (626, 1120), (255, 1068)], 0, 10.4, 2.6, 'hipped')
    for x, y in ((266, 975), (448, 1004), (633, 1032)):
        q = [(x - 17, y - 20), (x + 20, y - 15), (x + 16, y + 20), (x - 21, y + 15)]
        roof(q, 0, 11, 2.4, 'pyramidal')
    roof([(637, 1070), (666, 1070), (656, 1122), (629, 1118)], 0, 4, 1.2, 'round')
    p.append(part(px([(190, 1016), (256, 1022), (248, 1088), (183, 1081)]), 0, 9))
    p.append(part(s.circle((500 - 1050) * .16, (221 - 500) * .16, 3.8, 24), 9, 9.6))
    p.append(part(px([(190, 1088), (310, 1104), (305, 1125), (184, 1118)]), 0, .8))

    outline = px([(253, 150), (437, 170), (433, 262), (482, 262), (518, 268), (603, 392), (598, 465), (655, 520), (764, 612),
                  (797, 680), (822, 722), (905, 768), (912, 852), (828, 868), (806, 742), (738, 634), (682, 588), (640, 536),
                  (588, 562), (560, 827), (637, 835), (620, 966), (505, 962), (363, 947), (380, 819), (385, 803), (360, 800),
                  (228, 790), (240, 842), (225, 975), (287, 957), (653, 1017), (666, 1070), (656, 1122), (305, 1120),
                  (184, 1118), (190, 1022), (140, 1016), (175, 775), (201, 541), (222, 385)])
    # A hangar seen end on, with its doors.
    mark = ['....###....',
            '..#######..',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 300, 'g': mark}
