"""Cyprus Museum, Nicosia (N. Balanos, built from 1908 under George Jeffery, completed 1924): four long tile-roofed halls with
taller pavilions at the corners, round a court since filled with stores, and before them to the west the low entrance
range with its marble Ionic portico on Museum Street. On the north, the flat-roofed later galleries.

Plan: measured on an aerial photograph (Esri World Imagery); OpenStreetMap's outline is one block that takes in the main
building and matches it. The portico and the entrance range were seen in photographs from the street; trees hide the portico in
the aerial, so it is set on the axis of the entrance range and its depth is estimated. Heights are all estimated: the
portico and entrance read off a frontal photograph (columns about 5.3 m), the pavilions from an oblique one, the
stores in the court and the northern galleries from their shadows only.
`along` runs north-north-east down the street front (bearing 20.3), `out` runs east-south-east, away from the street; the
origin is the record's pin, which stands in the street about 25 m south-west of the portico.
"""


def draw(h):
    s = h.site(20.3, 35.171666666, 33.355277777)
    b, part = s.box, h.part
    p = [
        # The four halls round the court.
        part(b(-0.6, 9.0, 30.4, 56.6), 0, 10.2, 2.4, 'gabled'),
        part(b(32.8, 42.4, 31, 57.8), 0, 10.2, 2.4, 'gabled'),
        part(b(9.0, 32.8, 20.8, 30), 0, 10.2, 2.4, 'gabled'),
        part(b(8.0, 32.4, 56.6, 65.8), 0, 10.2, 2.4, 'gabled'),
        # The corner pavilions, a little taller, with a small ventilator on each.
        part(b(-0.8, 9.2, 20.6, 30.4), 0, 11.8, 2.8, 'hipped'),
        part(b(32.6, 42.6, 20.8, 31), 0, 11.8, 2.8, 'hipped'),
        part(b(-0.8, 8.0, 56.6, 66), 0, 11.8, 2.8, 'hipped'),
        part(b(32.4, 42.4, 57.8, 67), 0, 11.8, 2.8, 'hipped'),
    ]
    for a, o in ((4.2, 25.5), (37.6, 25.9), (3.6, 61.3), (37.4, 62.4)):
        p.append(part(b(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 11.2, 12.4))
    p += [
        # The court: a flat-roofed part and two tiled ones.
        part(b(10, 31, 30, 38), 0, 4.8),
        part(b(12, 30.4, 38, 43.6), 0, 6.4, 1.2, 'gabled'),
        part(b(11, 30, 43.6, 50.6), 0, 7, 1.4, 'gabled'),
        part(b(22.6, 29.6, 50.6, 54.6), 0, 5.6),
        # The entrance range: low wings, the raised block on the axis, the end rooms set apart.
        part(b(12, 31.4, 11.2, 20.8), 0, 8, 1.8, 'hipped'),
        part(b(17.6, 25.6, 10.6, 19), 0, 10.2, 1.2, 'hipped'),
        part(b(1.2, 10.8, 11, 19), 0, 6.2, 1.8, 'hipped'),
        part(b(36, 43, 11.4, 20), 0, 6.2, 1.8, 'hipped'),
        part(b(10.8, 12, 15, 20.8), 0, 4.5),
        part(b(31.4, 36, 15, 20.8), 0, 4.5),
        # The portico: steps, four columns, side piers, entablature and pediment.
        part(b(17.3, 25.9, 6.2, 11.2), 0, 0.5),
        part(b(18.0, 25.2, 7.2, 10.8), 5.8, 7.0),
        # The later galleries on the north.
        part(b(43.6, 57, 10.4, 17.6), 0, 6.6),
        part(b(45, 57, 17.6, 40.6), 0, 7.8),
        part(b(42.4, 57, 40.6, 49), 0, 8.4, 2, 'hipped'),
        part(s.ring([(43.6, 49), (57, 49), (57, 57.5), (51.6, 61), (49, 65.4), (43.6, 65.4)]), 0, 6.6),
    ]
    for a in (18.6, 20.6, 22.6, 24.6):
        p.append(part(s.circle(a, 7.9, 0.42, 12), 0.5, 5.8))
    for a in (18.6, 24.6):
        p.append(part(b(a - 0.35, a + 0.35, 9.9, 10.7), 0.5, 5.8))
    # The pediment, stepped so that its gable faces the street.
    for i in range(5):
        w = 3.8 * (1 - (i + 0.5) / 5.5)
        p.append(part(b(21.6 - w, 21.6 + w, 7.0, 10.8), 7.0 + 0.3 * i, 7.3 + 0.3 * i))
    o = s.ring([(-0.8, 20.6), (1.2, 20.6), (1.2, 11), (17.3, 11), (17.3, 6.2), (25.9, 6.2), (25.9, 11), (43.6, 11), (43.6, 10.4), (57, 10.4),
                (57, 57.5), (51.6, 61), (49, 65.4), (42.4, 65.4), (42.4, 67), (32.4, 67), (32.4, 66), (-0.8, 66)])
    # The portico: pediment, entablature, four columns, a step, with the raised block behind.
    mark = ['.#########.',
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    return {'o': [o], 'p': p, 'v': 110, 'g': mark}
