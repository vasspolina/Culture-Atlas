"""Dayton Art Institute, 456 Belmonte Park North, Dayton (Edward B. Green, 1930; rotunda entrance and galleries 1997).

Plan measured from an aerial photograph (Esri World Imagery, 0.22 m to the pixel), which OpenStreetMap's outline agrees
with to about two metres. Heights are estimated from two photographs on Wikimedia Commons ("The Dayton Art Institute,
Belmonte Park, Grafton Hill, Dayton, OH", the loggia over the stair, and the same with "Stoddard Ave", the rotunda):
the loggia front measures 27 m on the aerial and its wall is about two fifths of that high. The hill and the garden
stair below the loggia are left out, since the model stands on level ground. `q` takes the aerial's own pixels, so
`along` runs east and `out` runs south from the picture's middle.
"""
import math


def draw(h):
    s = h.site(90, 39.7664, -84.2014)
    m = 200 / 900

    def q(*pts):
        return s.ring([((x - 450) * m, (y - 450) * m) for x, y in pts])

    def wing(x0, y0, x1, y1, deep):
        """A strip `deep` pixels wide on the right-hand side of the line from the first point to the second."""
        d = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / d * deep, (x1 - x0) / d * deep
        return q((x0, y0), (x1, y1), (x1 + nx, y1 + ny), (x0 + nx, y0 + ny))

    part = h.part
    p = []
    # The flat roofs inside the two rings of galleries; the south one is open over the cloister garden.
    court = q((494, 652), (515, 637), (560, 651), (567, 677), (530, 711), (501, 694))
    south = q((455, 590), (640, 600), (650, 680), (535, 750), (470, 745))
    p.append([[south, court], 0, 7.0, 0, '', None, 0])
    p.append(part(q((455, 500), (570, 425), (640, 430), (660, 560), (600, 600), (480, 540)), 0, 8.0))
    # The galleries round them: tiled outside, metal inside, one ridge each.
    for a in ((433, 771, 394, 575, 65), (535, 808, 433, 771, 58), (697, 695, 535, 808, 66),
              (685, 395, 726, 560, 66), (566, 362, 685, 395, 60), (425, 490, 566, 362, 62)):
        p.append(part(wing(*a), 0, 10.8, 3.6, 'gabled'))
    # The loggia pavilion over the stair, on the south-east.
    p.append(part(q((652, 553), (733, 577), (697, 695), (616, 670)), 0, 14.4, 3.2, 'hipped'))
    # The metal-roofed hall between the two courts.
    p.append(part(q((484, 522), (608, 565), (592, 628), (457, 590)), 0, 12.0, 3.0, 'gabled'))
    # The low tiled walk round the cloister.
    for a in ((588, 640, 515, 609, 27), (515, 609, 472, 632, 25), (472, 632, 484, 706, 22), (484, 706, 530, 734, 22),
              (530, 734, 597, 685, 24), (597, 685, 588, 640, 26)):
        a = (a[2], a[3], a[0], a[1], a[4])
        p.append(part(wing(*a), 0, 8.2, 1.4, 'gabled'))
    # The glass pyramid over the north court.
    p.append(part(q((573, 455), (612, 458), (628, 490), (618, 524), (585, 534), (552, 520), (552, 485)), 8.0, 12.0, 3.4, 'pyramidal'))
    # The 1997 entrance: a low arched front and the red drum behind it.
    p.append(part(q((337, 487), (385, 450), (425, 490), (425, 560), (394, 575), (407, 645), (364, 608), (352, 560)), 0, 7.2))
    p.append(part(s.circle((407 - 450) * m, (533 - 450) * m, 35 * m), 0, 11.2))
    # North: the flat-roofed link and the school.
    p.append(part(q((313, 366), (388, 340), (482, 440), (432, 487)), 0, 9.0))
    p.append(part(q((296, 330), (345, 296), (390, 340), (320, 370)), 0, 8.0))
    p.append(part(q((223, 250), (342, 290), (300, 358), (173, 318), (190, 265)), 0, 9.0))
    # The tiled wing that closes the garden, and the small walled block and arcade beside it.
    p.append(part(q((418, 193), (446, 170), (505, 233), (470, 262)), 0, 10.0, 3.0, 'hipped'))
    p.append(part(q((428, 228), (472, 262), (436, 330), (384, 334), (366, 280)), 0, 10.0, 3.0, 'hipped'))
    p.append(part(q((525, 245), (578, 296), (543, 334), (490, 277)), 0, 4.0))
    p.append(part(q((490, 277), (500, 270), (565, 350), (555, 360)), 0, 4.0))
    outline = q((535, 808), (697, 695), (733, 577), (685, 395), (566, 362), (482, 440), (390, 340), (436, 330), (505, 233),
                (446, 170), (418, 193), (428, 228), (366, 280), (345, 296), (223, 250), (190, 265), (173, 318), (300, 358),
                (432, 487), (385, 450), (337, 487), (352, 560), (364, 608), (407, 645), (433, 771))
    # The loggia: three arches under the tiled roof, with the lower wings and the stair spreading to each side.
    mark = ['...#####...',
            '..#######..',
            '..#.#.#.#..',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########',
            '...........',
            '..#######..',
            '.##.###.##.',
            '##..###..##']
    return {'o': [outline, court], 'p': p, 'v': 287, 'g': mark}
