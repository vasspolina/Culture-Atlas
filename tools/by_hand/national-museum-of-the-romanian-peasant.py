"""National Museum of the Romanian Peasant, Soseaua Kiseleff 3, Bucharest: Nicolae Ghica-Budesti's red brick palace in the
Neo-Romanian manner, begun in 1912 and finished in 1941, with a central block of the 1960s behind it.

Measured: the outline and the inner court, from OpenStreetMap (relation 2552618). Seen: the Kiseleff front square on
(cIMeC's guide to museums) and along it from the south, and everything from above (Esri World Imagery), which gives the
roofs, the two glazed courts, the blocks behind and the long rear wing. No height is published. The front was scaled
from its photograph against the mapped length of 73.6 m: plinth and ground storey 8 m, loggia eave 16 m, upper eave 20 m,
ridge 26 m, tower gallery 31.5 m, its eave 37 m and tip 42 m; allow a tenth either way. The heights behind the front (9 to
20 m) come from how far each roof leans over its mapped wall in the aerial view, a rougher measure.

`along` runs north-north-west up the front from its south corner (bearing 338), `out` runs towards Soseaua Kiseleff.
"""
import math


def draw(h):
    s = h.site(338, 44.454207, 26.084295)
    b, part = s.box, h.part
    c = 37

    def cut(o0, o1, w, d):
        """The tower's plan, w each side of its middle, its corners cut by d."""
        return s.ring([(c - w + d, o0), (c - w, o0 + d), (c - w, o1 - d), (c - w + d, o1),
                       (c + w - d, o1), (c + w, o1 - d), (c + w, o0 + d), (c + w - d, o0)])

    p = [
        # The front: the wall behind the loggias, its attic, and the long slate roof.
        part(b(11, 62.6, -13.5, -4), 0, 20),
        part(b(6, 67.6, -14, -3.4), 20, 26, 6, 'hipped'),
        # The end pavilions, a little forward, with roofs of their own.
        part(b(0, 11, -13.5, 0), 0, 20.5),
        part(b(62.6, 73.6, -13.5, 0), 0, 20.5),
        part(b(-.9, 11.9, -14.4, .9), 20.5, 27, 6.5, 'hipped'),
        part(b(61.7, 74.5, -14.4, .9), 20.5, 27, 6.5, 'hipped'),
    ]
    # The loggias on each side of the tower: ground storey, columns, the wall over the arches, the lean-to eave.
    for a0, a1 in ((11, 31.2), (42.8, 62.6)):
        p.append(part(b(a0, a1, -4, -1.2), 0, 8.6))
        p.append(part(b(a0, a1, -1.7, -1.2), 8.6, 9.6))
        n = 6
        for i in range(n + 1):
            a = a0 + .5 + (a1 - a0 - 1) * i / n
            p.append(part(b(a - .4, a + .4, -2, -1.2), 9.6, 13.4))
        p.append(part(b(a0, a1, -4, -1.2), 13.4, 16))
        p.append(part(b(a0, a1, -4, -.4), 16, 16.5))
    p += [
        # The tower: shaft, gallery on its corbels, open arcade, deep eave and pyramid roof.
        part(b(c - 5.8, c + 5.8, -9.7, 1.6), 0, 21.5),
        part(b(c - 5.5, c + 5.5, -9.4, 1.3), 21.5, 30.6),
        part(cut(-10, 1.9, 6.1, 1.3), 30.6, 32.4),
        part(cut(-7.6, -.5, 3.8, .9), 32.4, 36),
        part(cut(-9.8, 1.7, 5.9, 1.2), 35.6, 37),
        part(cut(-11, 2.9, 7.1, 2.1), 37, 42, 5, 'pyramidal'),
        # The porch, with the balcony over it.
        part(b(c - 4.3, c + 4.3, 1.6, 4.6), 0, 8.2),
    ]
    for t in (-4.9, -2.9, -1, 1, 2.9, 4.9):
        for o in (-9.5, 1.4):
            p.append(part(b(c + t - .3, c + t + .3, o - .3, o + .3), 32.4, 35.6))
    for o in (-7.4, -5.2, -2.9, -.7):
        for t in (-5.6, 5.6):
            p.append(part(b(c + t - .3, c + t + .3, o - .3, o + .3), 32.4, 35.6))
    # The two side wings, each in three lengths under tiled roofs, the middle one standing out and a little higher.
    for a0, m0, w0, a1, m1, w1 in ((0, -2.4, -.3, 13, 13, 13), (60.4, 60.4, 60.4, 73.6, 75.9, 73.5)):
        p.append(part(b(a0, a1, -28, -13.5), 0, 19, 4.5, 'gabled'))
        p.append(part(b(m0, m1, -52.2, -28), 0, 20.5, 5.5, 'hipped'))
        p.append(part(b(w0, w1, -73.9, -52.2), 0, 19, 4.5, 'gabled'))
    p += [
        # The long rear wing, and the flat block against its court side.
        part(b(4, 69, -93.4, -73.9), 0, 18),
        part(b(3.4, 69.6, -94, -73.3), 18, 20.5, 2.5, 'hipped'),
        part(b(13.4, 60.2, -73.9, -62.8), 0, 14),
        # The block of the 1960s across the middle, and the two courts under glass.
        part(b(13, 60.4, -43.3, -23.4), 0, 13),
        part(b(18, 26, -31, -25), 13, 14.6),
        part(b(13, 29.5, -23.4, -13.5), 0, 9),
        part(b(48, 60.4, -23.4, -13.5), 0, 9),
        # Between the courts, behind the tower: a hipped stair hall and a round one with a pointed roof.
        part(b(29.5, 42, -23.4, -9.7), 0, 18, 4, 'hipped'),
        part(b(42, 48, -23.4, -13.5), 0, 13),
        part(s.circle(44.6, -16.2, 4.9, 12), 0, 18.5, 3.5, 'cone'),
    ]
    outline = [s.ring([(4, -93.4), (4, -73.9), (-.3, -73.9), (-.3, -52.2), (-2.4, -52.2), (-2.4, -28), (0, -28), (0, 0), (11, 0),
                       (11, -1.2), (31.2, -1.2), (31.2, 1.6), (32.7, 1.6), (32.7, 4.6), (41.3, 4.6), (41.3, 1.6), (42.8, 1.6),
                       (42.8, -1.2), (62.6, -1.2), (62.6, 0), (73.6, 0), (73.6, -28), (75.9, -28), (75.9, -52.2), (73.5, -52.2),
                       (73.5, -73.9), (69, -73.9), (69, -93.4)]),
               b(13.2, 60.2, -62.8, -43.3)]
    # The tower with its open gallery over the arcaded front.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '....#.#....',
            '....###....',
            '....###....',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': outline, 'p': p, 'v': 248, 'g': mark}
