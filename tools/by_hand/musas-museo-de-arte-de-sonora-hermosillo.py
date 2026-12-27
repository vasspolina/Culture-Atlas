"""MUSAS, Museo de Arte de Sonora, Boulevard Agustin de Vildosola, Villa de Seris, Hermosillo (opened 2009).

A curved stone-clad building: a long gallery block running north to south that ends in a round south drum, wrapped by
curved outer walls; a quarter-circle wing on the boulevard side, with a screen of woven metal strips between the two;
a fan-shaped south wing over a lower base; and, on the east, the entrance: a glass drum under a curved canopy beside a
tall blade of stone with the name on it.

Sources: OpenStreetMap way 658985718 (the outline of the whole, used as `o`), Esri World Imagery (the roofs, traced),
and three Flickr photographs: the boulevard side and two of the east entrance. No height is published. All heights are
estimated from the photographs, against the doors, the entrance steps and a bus; a guide gives four exhibition levels.
The amphitheatre and paved ramp added on the boulevard side, the visitor centre and the park are left out.

`along` is metres east of the pin, `out` metres south of it.
"""


def draw(h):
    s = h.site(90, 29.065742, -110.954291)
    part = h.part
    px = lambda pts: s.ring([((x - 500) * 0.14, (y - 500) * 0.14) for x, y in pts])
    p = []
    # The lower base under the south wing, with its terrace.
    p.append(part(px([(380, 590), (425, 565), (480, 600), (537, 612), (560, 640), (705, 600), (680, 640), (640, 672), (600, 690),
                      (560, 700), (490, 705), (470, 725), (408, 748), (388, 712), (398, 680)]), 0, 4.5))
    # The fan-shaped south wing, with the notch cut in its west side.
    p.append(part(px([(425, 565), (460, 535), (500, 515), (540, 505), (560, 530), (610, 552), (670, 540), (705, 500), (738, 545), (735, 570),
                      (728, 595), (705, 630), (680, 645), (650, 657), (600, 662), (550, 660), (508, 652), (537, 610), (480, 600), (445, 583)]), 0, 9.5))
    # The outer walls of the gallery block: the west wall curves in, the east wall curves out.
    p.append(part(px([(460, 100), (600, 86), (632, 100), (636, 160), (640, 210), (650, 255), (668, 295), (703, 346), (690, 375), (675, 398),
                      (697, 425), (703, 455), (700, 490), (680, 525), (650, 545), (610, 553), (575, 543), (548, 515), (535, 480), (527, 430),
                      (518, 370), (500, 310), (475, 250), (460, 200), (453, 150)]), 0, 12.5))
    # The gallery block inside them, ending in the drum.
    p.append(part(px([(472, 118), (598, 86), (632, 235), (665, 398), (682, 420), (690, 450), (684, 485), (662, 510), (625, 522), (590, 514),
                      (563, 490), (545, 450), (530, 380), (510, 280)]), 12.5, 13.6))
    # The higher prow at the north end.
    p.append(part(px([(462, 76), (562, 82), (470, 112), (460, 135), (455, 105)]), 0, 14.8))
    # The rooftop box over the lift.
    p.append(part(px([(528, 346), (577, 332), (585, 378), (538, 391)]), 13.6, 14.8))
    # The quarter-circle wing on the boulevard.
    p.append(part(px([(392, 322), (430, 345), (475, 372), (522, 396), (527, 478), (495, 480), (455, 486), (430, 494), (412, 501), (395, 472),
                      (380, 440), (370, 405), (373, 365)]), 0, 11.5))
    # The woven metal screen between it and the gallery block.
    p.append(part(px([(480, 285), (486, 292), (462, 318), (440, 352), (432, 346), (452, 312)]), 0, 11.0))
    # The entrance: the glass drum, the curved canopy over it, and the steps.
    p.append(part(px([(690, 375), (703, 390), (712, 415), (716, 445), (712, 475), (700, 500), (680, 490), (680, 400)]), 0, 8.6))
    p.append(part(px([(703, 346), (720, 378), (730, 415), (732, 450), (727, 480), (712, 512), (700, 500), (712, 475), (716, 445), (712, 415),
                      (703, 390), (690, 375)]), 8.6, 12.0))
    p.append(part(px([(716, 390), (742, 400), (750, 445), (745, 485), (730, 510), (712, 512)]), 0, 0.9))
    # The blade with the name.
    p.append(part(px([(692, 488), (700, 480), (763, 524), (755, 542)]), 0, 14.5))
    outline = [(-5.5, 56.3), (-6.7, 52.5), (-7.3, 46.4), (-6.1, 38.9), (1.4, 11.8), (-16.7, 22.3), (-17.9, 19.1), (-18.7, 14.8), (-18.6, 10.1),
               (-16.9, 4.7), (-13.5, -1.6), (-14.0, -11.6), (-16.7, -9.4), (-21.7, -12.1), (-19.0, -24.7), (-21.3, -27.9), (-20.3, -33.3),
               (-16.9, -32.5), (8.8, -26.4), (18.1, -23.2), (24.6, -18.8), (28.6, -13.3), (30.2, -6.9), (34.3, -9.5), (35.3, -7.5), (29.5, -3.5),
               (31.6, 3.2), (31.5, 7.8), (29.9, 13.9), (27.1, 19.8), (22.8, 27.2), (18.1, 40.8), (16.5, 51.4), (8.6, 55.7)]
    return {
        'o': [s.ring([(x, -y) for x, y in outline])],
        'p': p,
        'v': 275,
        'g': [
            '...##......',
            '...##......',
            '...#####...',
            '...#######.',
            '##.##...###',
            '##.##.#.###',
            '##.##.#.#.#',
            '##.##.#.##.',
            '##.##.#.#.#',
            '###########',
        ],
    }
