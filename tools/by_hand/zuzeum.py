"""Zuzeum, Riga: the old cork factory (Edmund von Trompowsky, 1910) rebuilt as an art centre by Annvil in 2020, as the
project's published notes give it: low brick halls under roof lights, the factory chimney rising out of them, and a roof
terrace that carries the name in big letters.

The plan is OpenStreetMap's outline. The roof lights, chimney, stair house, terrace and sign are placed from the aerial
picture (Esri) and the architects' own aerial views and drawing (ArchDaily). No height is published. Brick walls of about
7 to 8 m are scaled from the window bays in a street view (Flickr); the chimney (about 30 m) and the sign (13 m at its
top) are in proportion to them in the aerial view, so all are estimates.
`along` runs east-north-east, away from Lacplesa iela (bearing 75), `out` runs south-south-east, to the car park.
"""


def draw(h):
    s = h.site(75, 56.9479827, 24.134618)
    part, ring, box = h.part, s.ring, s.box

    def roof(r, base, top, rise, shape, down):
        q = part(r, base, top, rise, shape)
        q[5] = down
        return q

    p = [
        # The hall along the court, the north hall with its gable to the court, the back hall, the low south wing.
        roof(ring([(-25.7, -15.2), (1.8, -16.2), (27.3, -14.1), (27.3, 2.0), (-28.6, 2.0)]), 0, 8.4, 1.6, 'gabled', 165),
        roof(ring([(1.2, -31.1), (28.1, -32.4), (28.6, -22.1), (27.3, -14.1), (1.8, -16.2)]), 0, 8.4, 2.0, 'gabled', 165),
        roof(ring([(-4.5, 2.0), (27.3, 2.0), (27.4, 15.6), (-4.5, 17.0)]), 0, 7.6, 1.4, 'skillion', 165),
        roof(ring([(-7.8, 17.0), (3.5, 16.7), (4.1, 34.9), (-7.3, 35.4)]), 0, 5.6, 1.0, 'gabled', 75),
        # The terrace over the corner by the street, its white screen, and the stair house behind it.
        part(ring([(-28.6, 2.0), (-4.5, 2.0), (-4.5, 17.1), (-34.3, 18.1), (-29.7, 6.9)]), 0, 6.9),
        part(box(-27.6, -9.0, 1.6, 2.2), 6.9, 8.2),
        part(box(-9.5, -2.5, 1.6, 8.6), 6.9, 10.4),
        # The street front's stepped brick parapet, and the one along the car park.
        part(ring([(-34.3, 18.1), (-29.7, 6.9), (-29.1, 6.9), (-33.6, 18.1)]), 0, 7.4),
        part(ring([(-29.7, 6.9), (-28.0, -2.5), (-27.4, -2.5), (-29.1, 6.9)]), 0, 7.7),
        part(ring([(-28.0, -2.5), (-26.6, -11.0), (-26.0, -11.0), (-27.4, -2.5)]), 0, 8.4),
        part(ring([(-26.6, -11.0), (-25.9, -15.3), (-25.3, -15.3), (-26.0, -11.0)]), 0, 7.7),
        part(ring([(-34.3, 18.1), (-7.8, 17.2), (-7.8, 16.7), (-34.3, 17.6)]), 0, 7.4),
        # The factory chimney: a wide foot and three narrowing lengths.
        part(s.circle(-3.0, -6.6, 1.75, 16), 0, 12.0),
        part(s.circle(-3.0, -6.6, 1.55, 16), 12.0, 19.0),
        part(s.circle(-3.0, -6.6, 1.35, 16), 19.0, 29.0),
        part(s.circle(-3.0, -6.6, 1.55, 16), 29.0, 30.0),
    ]
    # The roof lights: wedges facing north, and between them wedges facing south.
    for a, o in ((-13.0, -13.6), (0.6, -14.2), (10.0, -13.6), (20.5, -13.4), (8.6, -29.8), (19.6, -29.8)):
        p.append(roof(box(a, a + 6.0, o, o + 7.0), 6.8, 10.0, 2.4, 'skillion', 165))
    for a in (-19.5, -10.5, 3.0, 13.5):
        p.append(roof(box(a, a + 5.5, -5.6, 0.6), 6.8, 9.6, 2.2, 'skillion', 345))
    # The sign: four steel posts, two rails, six letters.
    for a in (-23.0, -18.2, -13.4, -8.6):
        p.append(part(box(a - 0.2, a + 0.2, 10.4, 10.8), 6.9, 13.0))
    p.append(part(box(-23.0, -8.6, 10.5, 10.7), 8.4, 8.7))
    p.append(part(box(-23.0, -8.6, 10.5, 10.7), 12.2, 12.5))
    for i in range(6):
        a = -22.4 + i * 2.3
        p.append(part(box(a, a + 1.7, 10.8, 11.0), 9.1, 11.9))
    outline = ring([(1.2, -31.1), (28.1, -32.4), (28.6, -22.1), (27.3, -14.1), (27.4, 15.6), (3.5, 16.7), (4.1, 34.9), (-7.3, 35.4), (-8.0, 17.2),
                    (-34.3, 18.1), (-29.7, 6.9), (-25.9, -15.2), (1.8, -16.2)])
    # The chimney, the sign on the roof, the arched windows of the street corner.
    mark = ['.#.........',
            '.#.........',
            '.#.#######.',
            '.#.#.#.#.#.',
            '.#.#######.',
            '.#..#...#..',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '##.##.##.##',
            '###########']
    return {'o': [outline], 'p': p, 'v': 25, 'g': mark}
