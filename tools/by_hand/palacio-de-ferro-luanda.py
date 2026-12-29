"""Palácio de Ferro, Rua Major Kanhangulo, Luanda (an iron house of the 1890s, often credited to Gustave Eiffel without
any record of it; restored 2009).

From seven photographs on Flickr (the stair front, both gable ends and the garden side) and Esri's aerial view. A
corrugated-iron core of two floors inside a gallery on thin iron columns that runs round all four sides on both floors;
a low roof over the gallery, a gabled roof over the core with a raised length along its ridge; on the street front a
double stair up to a landing, and a tall openwork screen above it.

Measured: the roof, 28.7 by 15 m, and its place, from the aerial view. OpenStreetMap's outline has the same size and
bearing but lies about 8 m to the south-west, while its neighbours fit the aerial view, so the aerial place is used.
Estimated from the height of the doors in the photographs: gallery floor 4.8 m, eaves 7.8 m, ridge 10.6 m, raised ridge
11.4 m, screen 11.6 m; the gallery's depth and the number of columns. `along` runs north-east with the front, `out`
runs south-east to the street.
"""


def draw(h):
    s = h.site(55.3, h.pin[0] + 5.0 / 111320, h.pin[1] + 6.1 / 110004)
    part = h.part
    A, O, G = 14.3, 7.5, 2.6                 # half length, half width, depth of the gallery

    def slope(a0, a1, o0, o1, base, top, roof, bearing):
        return [[s.box(a0, a1, o0, o1)], base, top, roof, 'skillion', bearing, 0]

    ca, co = A - G, O - G
    p = [part(s.box(-A, A, -O, O), 0, 0.2)]
    p.append(part(s.box(-ca, ca, -co, co), 0.2, 8.4))
    p.append(part(s.box(-ca, ca, -co, co), 8.4, 10.6, 2.2, 'gabled'))
    p.append(part(s.box(-7.5, 7.5, -1.5, 1.5), 10.0, 11.4, 0.9, 'gabled'))
    # The gallery: its floor, its rail, and the low roof that falls outward on each side.
    p.append(part(s.box(-A, A, -O, O), 4.5, 4.9))
    for a0, a1, o0, o1 in ((-A, A, O - 0.15, O), (-A, A, -O, 0.15 - O), (-A, 0.15 - A, -O, O), (A - 0.15, A, -O, O)):
        p.append(part(s.box(a0, a1, o0, o1), 4.9, 5.8))
    p.append(slope(-A, A, co, O, 7.6, 8.5, 0.7, 145.3))
    p.append(slope(-A, A, -O, -co, 7.6, 8.5, 0.7, 325.3))
    p.append(slope(ca, A, -co, co, 7.6, 8.5, 0.7, 55.3))
    p.append(slope(-A, -ca, -co, co, 7.6, 8.5, 0.7, 235.3))
    # The columns.
    c = 0.14
    for i in range(8):
        a = (A - 0.2) * (2 * i / 7 - 1)
        for o in (-O + 0.2, O - 0.2):
            p.append(part(s.box(a - c, a + c, o - c, o + c), 0.2, 7.7))
    for a in (-A + 0.2, A - 0.2):
        for o in (-3.7, 0, 3.7):
            p.append(part(s.box(a - c, a + c, o - c, o + c), 0.2, 7.7))
    # The street front: the landing on two columns, a flight down to each side, and the stepped screen above the eaves.
    p.append(part(s.box(-2.2, 2.2, O, O + 2.4), 4.5, 4.9))
    p.append(part(s.box(-2.2, 2.2, O + 2.25, O + 2.4), 4.9, 5.8))
    for a in (-2.0, 2.0):
        p.append(part(s.box(a - c, a + c, O + 2.0, O + 2.3), 0, 4.5))
    for i in range(7):
        z = 4.3 - i * 0.62
        for sign in (-1, 1):
            a0, a1 = sorted((sign * (2.2 + i), sign * (3.2 + i)))
            p.append(part(s.box(a0, a1, O + 0.6, O + 2.3), max(0, z - 0.7), z))
    p.append(part(s.box(-3.8, 3.8, O - 0.5, O - 0.2), 7.8, 10.4))
    p.append(part(s.box(-1.9, 1.9, O - 0.5, O - 0.2), 10.4, 11.6))
    for a in (-3.8, 3.6):
        p.append(part(s.box(a, a + 0.2, co, O - 0.5), 8.3, 10.4))
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.##.#.##.#',
            '###..#..###']
    return {'o': [s.box(-A, A, -O, O)], 'p': p, 'v': 350, 'g': mark}
