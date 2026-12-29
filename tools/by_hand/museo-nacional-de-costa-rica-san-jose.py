"""Museo Nacional de Costa Rica, San José: the former Bellavista barracks, on the hill above the Plaza de la Democracia.

Four ranges round a garden court; two crenellated turrets with a double stair between them on the west front, the side
the museum is known from; terraces and low flat blocks before that front; round corner towers at the north-east and
south-east; two red-roofed houses to the east. Begun 1917 as a barracks, the museum's home since 1950 (La Nacion).

Plan measured on Esri World Imagery (0.13 m a pixel), moved 2 m west and 1 m north to agree with OpenStreetMap's outline,
which is right in size. Heights are estimates, none is published: scaled from photographs of the west front by the
turrets' measured spacing (10.6 m) and by people at the gate and on Avenida 2. Parapet about 12.4 m above the plaza,
turrets 14.2 m, corner towers 14.5 m, retaining walls 4.5 m. The hill itself rises to the east; the map is flat, so the
garden court and the east garden are drawn as a terrace at the height of their south retaining wall. The heights of the
east houses are the least certain.

Points are written as pixels of that aerial picture (x east, y south); `P` turns them to metres (along north, out east).
"""


def draw(h):
    s = h.site(0)
    p = []

    def P(x, y):
        return (-7.9 - (y - 500) * 0.13, 29.7 + (x - 500) * 0.13)

    def quad(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring([P(*q) for q in pts]), base, top, roof, shape))

    def rect(x0, x1, y0, y1, base, top, roof=0, shape=''):
        quad([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], base, top, roof, shape)

    def drum(x, y, r, base, top):
        p.append(h.part(s.circle(*P(x, y), r, 24), base, top))

    # The terrace: the garden court and the east garden behind their retaining walls.
    quad([(372, 160), (584, 160), (560, 815), (380, 800)], 0, 4.5)
    quad([(666, 98), (880, 105), (840, 480), (806, 930), (620, 908)], 0, 4.5)
    # The four ranges, low tiled roofs behind plain parapets.
    quad([(322, 85), (386, 88), (372, 640), (291, 640)], 0, 13.0, 0.9, 'gabled')
    quad([(330, 84), (660, 98), (658, 160), (332, 170)], 0, 13.0, 0.9, 'gabled')
    quad([(584, 100), (662, 102), (636, 880), (556, 876)], 0, 13.0, 0.9, 'gabled')
    quad([(385, 790), (634, 815), (612, 900), (382, 872)], 0, 13.0, 0.9, 'gabled')
    # The parapets that stand along the street sides.
    quad([(322, 85), (328, 85), (297, 640), (291, 640)], 11.8, 12.6)
    quad([(382, 866), (612, 894), (612, 900), (382, 872)], 11.8, 12.6)
    # The garden-side bay behind the entrance.
    quad([(330, 425), (366, 455), (376, 490), (366, 530), (330, 560)], 4.5, 12.0)
    # West front: the two turrets, each with a wider crown, and the bay between them.
    for x, y in ((301, 419), (296, 500)):
        drum(x, y, 2.0, 0, 13.3)
        drum(x, y, 2.3, 13.3, 14.2)
    rect(290, 304, 419, 500, 0, 12.9)
    rect(286, 300, 446, 474, 11.2, 12.9)
    # The double stair: a landing at the upper door, falling in steps both ways, and the round balcony below it.
    rect(279, 294, 440, 480, 0, 8.4)
    for k in range(4):
        z = 7.6 - k * 0.9
        rect(279, 287, 433 - 9 * k, 442 - 9 * k, 0, z)
        rect(278, 286, 478 + 9 * k, 487 + 9 * k, 0, z)
    drum(276, 460, 2.2, 0, 4.9)
    drum(276, 460, 2.2, 7.0, 7.7)
    # Before the front: the terrace, cut by the entrance stair, and the walls to the plaza.
    quad([(201, 285), (268, 285), (260, 405), (198, 405)], 0, 4.0)
    quad([(260, 285), (314, 285), (302, 420), (252, 420)], 0, 3.4)
    quad([(198, 510), (248, 510), (246, 630), (184, 630)], 0, 4.0)
    quad([(248, 500), (298, 500), (291, 640), (244, 640)], 0, 3.4)
    quad([(252, 420), (290, 420), (288, 500), (247, 500)], 0, 3.4)
    for k in range(4):
        rect(208 + 10 * k, 252, 446, 474, 0.75 * k, 0.75 * (k + 1))
    quad([(200, 405), (205, 405), (204, 446), (199, 446)], 0, 2.6)
    quad([(198, 474), (203, 474), (202, 510), (197, 510)], 0, 2.6)
    # The low block at the north-west, with a skylight.
    quad([(208, 60), (322, 80), (314, 285), (201, 280)], 0, 7.0)
    rect(238, 291, 170, 228, 7.0, 9.0, 2.0, 'pyramidal')
    # The low block at the south-west, two dark roof slopes behind its walls.
    quad([(182, 632), (382, 642), (382, 872), (168, 862)], 0, 8.2, 1.4, 'gabled')
    # The corner towers with their heavy crowns.
    for x, y in ((666, 108), (620, 906)):
        drum(x, y, 3.0, 2.6, 13.0)
        drum(x, y, 3.8, 13.0, 14.5)
    # The houses to the east.
    quad([(694, 152), (766, 150), (752, 380), (688, 378)], 4.5, 10.2, 1.6, 'gabled')
    quad([(756, 122), (868, 134), (862, 210), (752, 206)], 4.5, 10.4, 1.6, 'hipped')
    quad([(752, 206), (832, 210), (824, 370), (746, 372)], 4.5, 9.4, 1.4, 'hipped')
    rect(652, 698, 398, 560, 4.5, 8.0, 0.8, 'gabled')
    rect(722, 788, 400, 500, 4.5, 8.4, 1.4, 'hipped')
    outline = [P(*q) for q in [(208, 60), (640, 78), (666, 78), (694, 100), (880, 105), (840, 480), (806, 930), (620, 936), (168, 862), (184, 630), (198, 405)]]
    # Its mark: the west front, the two turrets over the stair.
    mark = ['...#.#.#...',
            '..##...##..',
            '..##.#.##..',
            '###########',
            '#.##...##.#',
            '####.#.####',
            '###.###.###',
            '##.##.##.##',
            '#.###.###.#']
    # From the plaza: the camera looks east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 92, 'g': mark}
