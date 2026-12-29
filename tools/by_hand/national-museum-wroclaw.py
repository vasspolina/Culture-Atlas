"""National Museum in Wroclaw, Plac Powstancow Warszawy 5, once the offices of the Silesian province.

Built 1883-1886 to the design of Karl Friedrich Endell (mnwr.pl): four red-roofed ranges round two courts, stepped
gables at the corners and over the entrance, and a low modern hall between the courts. From the city's photographs of
October 2025 taken from the air and from the square (wroclaw.pl) and the view from above (Esri World Imagery).

Measured: the outline and courts (OpenStreetMap, relation 1442961). The heights come from fitting a camera to the
photograph of the front against that outline: eaves 16.8 m, ridges 24, the entrance gable 32 to its finial, the corner
gables about 26.5; good to about a metre. The backs' and sides' gables, seen at an angle, are given the same heights;
the hall in the middle and the additions in the courts are estimates.

`along` runs east-southeast with the front and `out` south-southwest, toward the square, from 51.111, 17.0475.
"""


def draw(h):
    s = h.site(115, 51.111, 17.0475)
    part = h.part
    b = s.box
    e, r = 16.8, 24               # eaves and ridges
    p = []
    # The four ranges.
    for q in ((-27.8, 57.8, 24.8, 35.9), (-27.5, 57, -16.5, -5.4), (-27.9, -17.2, -11, 30), (46.8, 57.8, -11, 30)):
        p.append(part(b(*q), 0, r, r - e, 'gabled'))
    # The corners: cross roofs behind each gable, over bays that stand a little forward.
    f = 26
    for q in ((-27.7, -17.1, 20, 36.6), (46.7, 57.9, 20, 36.9), (-18.1, -10.5, -24.3, -8), (40.5, 51.2, -24.5, -8),
              (-28.9, -14, 25.1, 35.8), (43.5, 58.7, 24.9, 35.8), (-28.9, -12, -16.5, -5.7), (42, 58.5, -16.8, -5.9)):
        p.append(part(b(*q), 0, f, f - e, 'gabled'))
    # The low bays with leaded roofs in the two back corners.
    p.append(part(b(-27.3, -18.1, -22, -16), 0, 20, 3.6, 'pyramidal'))
    p.append(part(b(51, 56.8, -22.2, -16), 0, 20, 3.6, 'pyramidal'))

    # A stepped gable: steps of (half width, bottom, top) on a wall that faces out ('o') or along ('a').
    def gable(way, c, face, steps, t=.9):
        for w, z0, z1 in steps:
            lo, hi = min(face, face - t), max(face, face - t)
            p.append(part(b(c - w, c + w, lo, hi) if way == 'o' else b(lo, hi, c - w, c + w), z0, z1))
    small = ((3.9, e, 20.4), (2.5, 20.4, 23.6), (1.2, 23.6, 25.6), (.5, 25.6, 27.8))
    gable('o', -22.4, 36.9, small)
    gable('o', 52.3, 37.1, ((4, e, 19.6),))
    gable('o', -14.3, -23.7, small[1:])
    gable('o', 45.8, -23.8, small)
    for c in (-11.1, 30.4):
        gable('a', c, -28.2, small)
        gable('a', c, 58.7, small[:2])
    # The entrance: a tall gabled bay between two small roofs, a steep roof behind.
    p.append(part(b(5, 24.2, 30, 38.9), 0, 17.4))
    p.append(part(b(8.7, 20, 24, 40), 0, 18))
    p.append(part(b(8.2, 20.5, 22, 38.6), 17.4, 27.6, 10.2, 'gabled'))
    p.append(part(b(5, 8.7, 35, 38.9), 17.4, 20.4, 3, 'pyramidal'))
    p.append(part(b(20, 24.2, 35, 38.9), 17.4, 20.4, 3, 'pyramidal'))
    gable('o', 14.3, 40, ((5.2, 18, 21), (3.7, 21, 24.4), (2.4, 24.4, 27.2), (1.4, 27.2, 29.6), (.7, 29.6, 32)))
    p.append(part(b(11.5, 17.2, 39.9, 42.2), 0, 4.8))
    # The middle of the river side.
    p.append(part(b(8.5, 21.3, -18.1, -4), 0, 27.5, 10.7, 'gabled'))
    gable('o', 14.9, -17.4, small)
    # Between the courts: the low hall with its glazed roof; the additions in each court.
    p.append(part(b(.8, 28.9, -5.4, 24.8), 0, 17.6))
    p.append(part(b(9, 20, -3, 21), 17.6, 19.4, 1.8, 'gabled'))
    p.append(part(b(-17.2, -12.4, 2.6, 17), 0, 21, 4.2, 'hipped'))
    p.append(part(b(42.1, 46.8, 3.5, 15.8), 0, 21, 4.2, 'hipped'))
    for a, o in ((-15, -3.6), (-15, 23), (44.6, -3.7), (44.6, 22)):
        p.append(part(s.circle(a, o, 2.5, 16), 0, 19.5, 2.7, 'cone'))
    o = s.ring([(-29, -16.5), (-27.3, -22), (-18.1, -24.2), (-10.5, -24.5), (-10, -16), (8.5, -16.1), (8.5, -18.1), (21.3, -18.1),
                (21.4, -16.3), (40.5, -16.5), (40.4, -24.5), (51.2, -24.6), (51.3, -22.2), (56.8, -22.2), (58.6, -16.8), (57.8, -5.9),
                (57.8, 24.9), (58.8, 35.8), (57.9, 37), (46.7, 37), (46.7, 35.9), (24.2, 35.9), (24.2, 39.9), (5, 40), (4.9, 36),
                (-17.1, 35.9), (-17.1, 36.8), (-27.7, 36.8), (-28.8, 35.8), (-27.9, 24.9), (-27.9, -5.7)])
    # The front: the stepped entrance gable over the long roof, a gable at each end.
    mark = ['.....#.....',
            '.....#.....',
            '#...###...#',
            '##.#####.##',
            '###########',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.#####']
    return {'o': [o, b(-17.2, .8, -5.4, 24.8), b(28.9, 46.8, -5.4, 24.8)], 'p': p, 'v': 8, 'g': mark}
