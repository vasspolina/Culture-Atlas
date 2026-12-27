"""Latvian National Opera, Riga: Ludwig Bohnstedt's city theatre of 1860-1863, rebuilt after the fire of 1882 by Reinhold
Schmaeling, with the later wing on the canal side.

Plan: OpenStreetMap's outline and parts, checked against an aerial view. The front's heights are scaled off two square-on
photographs from its width (27.4 m): columns from 5.8 m to 15 m, pediment 20.3 m, side wings 17 m, cornice 24.7 m. The
stage house (34 m), the canal wing (12 to 24 m) and the back (22 m) keep OpenStreetMap's heights; the chimney by the
canal (about 27 m) is estimated from a photograph. Left out: the storage building and yard behind.
`along` runs north-east across the front (bearing 62), `out` runs south-east, from the front toward the stage; the
portico starts at out = -32.6.
"""


def draw(h):
    s = h.site(62, 56.94933, 24.11437)
    b, part = s.box, h.part
    p = [
        # The auditorium block, its cornice and hipped roof; the taller stage house behind it.
        part(b(-27.6, -0.8, -27.6, 8.5), 0, 28.0, 3.5, 'hipped'),
        part(b(-28.2, -0.2, -28.2, 8.5), 23.4, 24.7),
        part(b(-27.9, -0.1, 8.5, 36.0), 0, 34.0, 5.0, 'hipped'),
        # The bronze group on the front's parapet.
        part(b(-15.6, -12.6, -27.9, -26.7), 24.7, 26.4),
        part(b(-14.7, -13.5, -27.8, -26.8), 26.4, 27.4),
        # The side wings.
        part(b(-33.9, -27.6, -24.6, 32.9), 0, 17.0),
        part(b(-0.8, 6.3, -24.6, 31.5), 0, 17.0),
        # The portico: a base with five doors, six columns, the beam and the pediment.
        part(b(-23.4, -4.1, -28.6, -27.6), 0, 17.6),
        part(b(-23.4, -4.1, -32.8, -28.6), 4.6, 5.8),
        part(b(-23.4, -4.1, -32.8, -27.6), 15.0, 17.4),
        [[b(-24.0, -3.5, -33.2, -27.6)], 17.4, 20.3, 2.9, 'gabled', 62, 0],
        part(b(-23.4, -4.1, -29.6, -28.6), 0, 4.6),
        # The canal wing: glass gallery, sloping hall, flat outer range, and the block under a pyramid roof.
        part(b(6.3, 8.8, -16.8, 11.1), 0, 15.6),
        [[b(8.8, 19.0, -16.8, 11.0)], 0, 16.0, 2.0, 'skillion', 332, 0],
        part(s.ring([(8.8, -19.7), (28.7, -19.7), (28.5, 11.0), (19.0, 11.0), (19.0, -16.8), (8.8, -16.8)]), 0, 12.0),
        part(b(6.4, 28.5, 11.0, 31.5), 0, 24.0, 5.0, 'pyramidal'),
        part(b(18.0, 28.2, 31.5, 39.3), 0, 18.0),
        part(b(28.5, 34.5, 7.7, 24.4), 0, 5.0),
        part(b(28.6, 34.5, -15.8, 0.1), 0, 5.0),
        # The low cafe in front of it, ending in a round room.
        part(b(17.8, 31.2, -39.6, -19.7), 0, 5.0),
        part(s.circle(21.9, -40.6, 4.2, 20), 0, 6.8, 1.8, 'cone'),
        # The chimney of the theatre's old power house.
        part(b(34.0, 38.0, -1.8, 2.2), 0, 4.5),
        part(s.circle(36.0, 0.2, 1.3, 12), 4.5, 25.6),
        part(s.circle(36.0, 0.2, 1.7, 12), 25.6, 27.0),
        # The back of the stage, with its half-round end.
        [[b(-23.6, -4.2, 36.0, 52.5)], 0, 22.0, 4.0, 'gabled', 62, 0],
        part(s.circle(-14.1, 52.0, 6.4, 24), 0, 21.0, 3.0, 'cone'),
    ]
    for i in range(6):
        p.append(part(s.circle(-22.4 + 3.46 * i, -31.9, 0.6, 10), 5.8, 15.0))
        p.append(part(b(-23.3 + 3.46 * i, -21.5 + 3.46 * i, -32.6, -31.2), 0, 4.6))
    outline = s.ring([(-33.9, -24.6), (-28.0, -24.6), (-28.0, -28.0), (-23.4, -28.0), (-23.4, -32.8), (-4.1, -32.8), (-4.1, -28.0), (-0.5, -28.0),
                      (-0.5, -24.6), (6.3, -24.6), (6.3, -16.8), (8.8, -16.8), (8.8, -19.7), (17.8, -19.7), (17.8, -44.8), (26.1, -44.8), (26.1, -39.6), (31.2, -39.6),
                      (31.2, -19.7), (34.5, -15.8), (34.5, -1.8), (38.0, -1.8), (38.0, 2.2), (34.5, 2.2), (34.5, 24.4), (28.5, 24.4), (28.2, 39.3), (18.0, 39.3), (18.0, 31.5),
                      (6.3, 31.5), (0, 31.5), (0, 36.0), (-4.2, 36.0), (-4.2, 52.5), (-7.7, 52.5), (-14.1, 58.4), (-20.5, 52.5), (-23.6, 52.5), (-23.6, 36.0), (-28.0, 36.0),
                      (-28.0, 32.9), (-33.9, 32.9)])
    # The front: the tall attic with its bronze group, the pediment on its columns, the lower side wings.
    mark = ['.....#.....',
            '.#########.',
            '.#.......#.',
            '.#...#...#.',
            '.#.#####.#.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##']
    return {'o': [outline], 'p': p, 'v': 137, 'g': mark}
