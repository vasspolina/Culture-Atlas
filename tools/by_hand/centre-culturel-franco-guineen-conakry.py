"""Centre culturel franco-guinéen Sory Kandia Kouyaté, Conakry: the long two-storey house, its white arch and the curved hall.

A two-storey block of three roofs side by side, 30 m long, with the name on a white box standing forward on two red
posts at the north-east end of the front; beside it a white tower inside a tall pointed arch, and past a curved forecourt
a hall bent in a quarter ring round that tower. From three photographs of the front that carry the name (a 2012 weblog,
afrique.fr, RFI's picture of the forecourt) and Esri's dated satellite pictures (2021 to 2026). OpenStreetMap maps no
building here, so the plan is measured on the satellite picture, good to about 2 m. Heights read from the front
photograph: two storeys 6.5 m, the name box 7.2 m, the arch about 11.5 m against them; the curved hall about 8 m from the
oblique photograph, and the two roofs behind the front, which no photograph shows, from the length of their shadows
beside the hall's (rear one about 8 m, middle one taken as 7 m). The arch's place is good to a few metres only. The red
curved screen at the gate, the cafe shelters and the neighbours' pool are left out.
`along` runs north-east with the front, `out` runs south-east, towards the car park and the road.
"""
import math


def draw(h):
    s = h.site(43, 9.52465, -13.6895)
    p = [h.part(s.box(-21, 4, -15, -4), 0, 8),          # rear roof
         h.part(s.box(-20, 9, -4, 6), 0, 7),            # middle roof
         h.part(s.box(-21, 9, 6, 18), 0, 6.5),          # the front wing, two storeys
         # the name box, forward of the wall over an open porch on two posts
         h.part(s.box(-1.5, 9, 16.5, 19.5), 3.4, 7.2),
         h.part(s.box(1.6, 2.2, 18.8, 19.4), 0, 3.4),
         h.part(s.box(5.4, 6, 18.8, 19.4), 0, 3.4),
         # the white tower inside the arch
         h.part(s.box(9.8, 11.6, 14.2, 16), 0, 8.5),
         # the hall, a quarter ring round the tower
         h.part(s.arc(8, -2, 12, 20, -45, 35, 16), 0, 8)]
    # The arch: two ribs leaning together to a point.
    n, top, c = 14, 11.5, 10.7
    for i in range(n):
        w = 1.9 * math.sqrt(1 - (i + 0.5) / n)
        for side in (-1, 1):
            a = c + side * w
            p.append(h.part(s.box(a - 0.3, a + 0.3, 16, 16.6), top * i / n, top * (i + 1) / n))
    t = [math.radians(-45 + 80 * i / 16) for i in range(17)]
    hall = s.ring([(8 + 20 * math.cos(x), -2 + 20 * math.sin(x)) for x in t] +
                  [(8 + 12 * math.cos(x), -2 + 12 * math.sin(x)) for x in reversed(t)])
    house = s.ring([(-21, -15), (4, -15), (4, -4), (9, -4), (9, 14.2), (11.6, 14.2), (11.6, 16.6), (9, 16.6), (9, 19.5),
                    (-1.5, 19.5), (-1.5, 18), (-21, 18)])
    mark = ['.......#...',
            '......#.#..',
            '......#.#..',
            '.....#.#.#.',
            '.#####.#.#.',
            '######.#.#.',
            '######.#.#.',
            '#.#.##.#.#.',
            '######.#.#.',
            '#.#.#..#.#.']
    return {'o': [house, hall], 'p': p, 'v': 313, 'g': mark}
