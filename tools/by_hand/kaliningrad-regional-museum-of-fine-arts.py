"""Kaliningrad Regional Museum of Fine Arts, the former Königsberg stock exchange, Leninsky prospekt 83, Kaliningrad.

A long stone palace on the river, built 1870 to 1875 (OpenStreetMap): two arcaded floors on a rusticated base, a
higher middle with a row of small arches, balustrades round every roof, a columned loggia over wide steps at the west
end, and a lower arcaded wing along the water between two small corner towers. From six photographs (square, west
end, river) and a satellite picture.

Measured on OpenStreetMap's outline (70.3 x 35.4 m) and the satellite picture: the plans. Estimated from the
photographs, against the length of the front: the heights (wings 18 m, middle 23.5 m, river wing 11 m, corner towers
13.5 m), and the depth of the loggia and the steps.

`along` runs up the front on the square from west to east, `out` comes towards the square; the river is at -35.4.
"""


def draw(h):
    s = h.site(100, 54.705023, 20.506669)
    part = h.part
    p = []
    L, D = 70.3, 23.4

    def rail(a0, a1, o0, o1, z, t=0.4, up=1.1):
        for b in ((a0, a1, o1 - t, o1), (a0, a1, o0, o0 + t), (a0, a0 + t, o0 + t, o1 - t), (a1 - t, a1, o0 + t, o1 - t)):
            p.append(part(s.box(*b), z, round(z + up, 2)))

    # The long block: base, first floor, second floor, with the cornices that part them. The west end is the loggia.
    p.append(part(s.box(-0.3, L + 0.3, -D, 0.3), 0, 3.2))
    p.append(part(s.box(3.0, L, -D, 0), 3.2, 16.3))
    p.append(part(s.box(0, 3.0, -4.0, 0), 3.2, 16.3))
    p.append(part(s.box(0, 3.0, -D, -19.4), 3.2, 16.3))
    p.append(part(s.box(0, 3.0, -19.4, -4.0), 9.8, 10.8))
    for i in range(6):
        o = -6.2 - i * 2.2
        p.append(part(s.circle(0.7, o, 0.36, 8), 3.2, 9.8))
        p.append(part(s.circle(0.7, o, 0.32, 8), 10.8, 15.4))
    p.append(part(s.box(0, 3.0, -19.4, -4.0), 15.4, 16.3))
    p.append(part(s.box(-0.4, L + 0.4, 0, 0.4), 10.3, 10.8))
    p.append(part(s.box(-0.7, L + 0.7, -D - 0.6, 0.7), 16.3, 16.9))
    rail(-0.3, L + 0.3, -D, 0.3, 16.9)
    # The higher middle, its cornice and balustrade, the small box on its roof.
    p.append(part(s.box(18.0, 52.3, -D, 0.5), 3.2, 21.7))
    p.append(part(s.box(17.3, 53.0, -D - 0.7, 1.2), 21.7, 22.4))
    rail(17.7, 52.6, -D - 0.3, 0.8, 22.4)
    p.append(part(s.box(44.0, 51.0, -14.4, -10.0), 22.4, 24.2))
    # The wing along the river and its corner towers.
    p.append(part(s.box(1.5, 72.0, -35.4, -D), 0, 10.4))
    p.append(part(s.box(1.2, 72.3, -35.8, -D), 10.4, 11.0))
    p.append(part(s.box(4.6, 69.4, -35.6, -35.2), 11.0, 11.6))
    for a in (0.4, 69.4):
        p.append(part(s.box(a, a + 4.2, -35.8, -31.6), 0, 13.0))
        p.append(part(s.box(a - 0.4, a + 4.6, -36.2, -31.2), 13.0, 13.5))
    # The steps at the west end: a wide flight to the loggia, a narrower one to the river wing, and their side walls.
    for i in range(7):
        a, z = -1.0 * (i + 1), round(2.8 - 0.4 * i, 2)
        p.append(part(s.box(a, a + 1.0, -17.4, -6.0), 0, z))
        p.append(part(s.box(a, a + 1.0, -31.2, -25.6), 0, z))
    for o in (-6.0, -18.8, -25.6, -32.6):
        p.append(part(s.box(-4.2, -0.3, o, o + 1.4), 0, 3.6))
        p.append(part(s.box(-7.4, -4.2, o, o + 1.4), 0, 2.2))
    o = [s.ring([(0, 0), (L, 0), (L, -D), (72, -D), (72, -31.6), (73.6, -31.6), (73.6, -35.8), (0.4, -35.8), (0.4, -32.6), (-7.0, -32.6), (-7.0, -24.2), (0, -24.2),
                 (0, -18.8), (-7.0, -18.8), (-7.0, -4.6), (0, -4.6)])]
    # Its mark: the high middle over the long arcaded front.
    mark = ['..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': o, 'p': p, 'v': 28, 'g': mark}
