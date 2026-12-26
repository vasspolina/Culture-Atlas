"""Accademia Carrara, Piazza Giacomo Carrara 82, Bergamo (Simone Elia, 1807 to 1810).

Plan: OpenStreetMap's outline. The Lombardy heritage record (RL560-00002) describes a U open to the square with a
rectangular addition at the back: the main block has three floors and a middle standing forward, with giant half-columns
and a pediment; the two side wings have two floors and a pediment each. The long range north of the back garden, with
frescoed walls, is mapped as one with the museum but is not in that description: it is left out, as are the new garden's
walkway and bistro. Roofs from the straight-down aerial (Esri World Imagery), among them the big skylight of the
twelfth room and the metal roof of the rear addition.

No published height was found. The heights are estimated from "Accademia carrara, esterno dopo riapertura 01.JPG"
(Wikimedia Commons), scaled by the middle's mapped width of 12.1 m: entablature about 16.3 m, pediment 19.3 m, main
eaves about 14.2 m; the wings' eaves, about 10.8 m, from "Bergamo - Accademia Carrara (circa 1910).jpg" there. The
rear addition was seen only from above: its height is a guess.

`along` runs with the front, due east; `out` runs south, to the square.
"""


def draw(h):
    s = h.site(90, 45.7042, 9.6757)
    part = h.part
    p = [
        # The main block, three floors, and its roofs either side of the middle.
        part(s.ring([(-19.5, -16.0), (-6.2, -14.6), (22.6, -16.1), (22.2, -21.0), (30.2, -21.8), (30.5, -14.2), (33.6, -14.3), (34.6, -4.1),
                     (23.1, -3.8), (16.4, -3.1), (16.4, -2.2), (-1.3, -2.2), (-20.5, -2.0)]), 0, 14.2),
        part(s.box(-20.2, -1.0, -15.4, -1.8), 14.2, 17.4, 3.2, 'hipped'),
        part(s.ring([(16.0, -15.6), (33.8, -14.8), (34.8, -3.6), (16.4, -2.4)]), 14.2, 17.4, 3.2, 'hipped'),
        part(s.box(-1.3, 16.4, -2.2, -0.6), 0, 15.3),
        part(s.box(-1.7, 16.8, -2.6, 0.0), 14.9, 15.5),
        # The attic over the middle, and the skylight behind it.
        part(s.box(-0.6, 15.7, -9.0, -1.2), 14.2, 16.8),
        part(s.box(-1.1, 16.2, -9.5, -0.7), 16.8, 19.0, 2.2, 'hipped'),
        part(s.box(1.6, 13.6, -14.2, -9.5), 14.2, 17.0, 1.8, 'gabled'),
    ]
    # The middle: a ground floor, four half-columns on it, the entablature and the pediment.
    p += [
        part(s.box(1.8, 13.9, -0.6, 2.0), 0, 4.8),
        part(s.box(1.8, 13.9, -0.6, 1.0), 4.8, 14.6),
        part(s.box(1.6, 14.1, -0.6, 2.0), 14.6, 16.3),
        part(s.box(1.2, 14.5, -1.6, 2.5), 16.3, 16.7),
        part(s.box(1.2, 14.5, -5.0, 2.5), 16.7, 19.3, 2.6, 'gabled'),
        part(s.box(1.8, 13.9, 1.7, 2.0), 4.8, 5.8),
        part(s.circle(7.85, 1.0, 0.25, 8), 18.8, 20.0),
        part(s.circle(7.85, 1.0, 0.65, 12), 20.0, 21.2),
    ]
    p[-4][5] = 90       # its ridge runs back from the square
    for a in (2.6, 6.1, 9.6, 13.1):
        p.append(part(s.circle(a, 1.25, 0.6, 12), 4.8, 14.6))
    # The wings on the square, two floors, gable ends to the south.
    west = [(-20.6, -2.0), (-7.7, -2.0), (-7.7, 16.0), (-15.7, 16.1), (-21.9, 13.5)]
    east = [(23.1, -3.8), (34.6, -4.1), (37.4, -3.9), (37.8, 6.4), (33.0, 6.7), (33.6, 14.5), (25.1, 15.3)]
    p += [
        part(s.ring(west), 0, 10.8),
        part(s.box(-18.2, -7.3, -2.0, 16.4), 10.8, 13.3, 2.5, 'gabled'),
        part(s.ring([(-21.9, 13.5), (-18.2, 15.0), (-18.2, -2.0), (-20.6, -2.0)]), 10.8, 12.0, 1.2, 'skillion'),
        part(s.ring(east), 0, 10.8),
        part(s.ring([(22.8, -3.8), (32.2, -4.6), (34.0, 14.8), (24.7, 15.8)]), 10.8, 13.3, 2.5, 'gabled'),
    ]
    p[-3][5] = 270
    # The addition at the back.
    p += [
        part(s.box(-18.9, -7.7, -63.8, -16.0), 0, 11.0),
        part(s.ring([(-22.2, -18.0), (-18.9, -16.5), (-18.9, -58.0), (-21.2, -58.0)]), 0, 5.0),
        part(s.box(-19.1, -7.5, -43.5, -15.0), 11.0, 13.8, 2.8, 'hipped'),
        part(s.box(-19.1, -7.5, -64.0, -47.5), 11.0, 13.8, 2.8, 'hipped'),
    ]
    o = [s.ring([(23.1, -3.8), (25.1, 15.3), (33.6, 14.5), (33.0, 6.7), (37.8, 6.4), (37.4, -3.9), (34.6, -4.1), (33.6, -14.3), (30.5, -14.2),
                 (30.2, -21.8), (22.2, -21.0), (22.6, -16.1), (-6.0, -14.5), (-6.5, -16.0), (-7.7, -16.0), (-7.7, -63.8), (-18.9, -63.8),
                 (-18.9, -58.0), (-21.2, -58.0), (-22.2, -18.0), (-20.5, -1.5), (-21.9, 13.5), (-15.7, 16.1), (-7.7, 16.0), (-7.7, -2.2),
                 (-1.3, -2.2), (-1.3, -0.6), (1.8, -0.6), (1.8, 2.0), (13.9, 2.0), (13.9, -0.6), (16.4, -0.6), (16.4, -3.1)])]
    # Its mark: the pediment with its ball, four columns, the door.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '.#.#...#.#.',
            '.#.#.#.#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '###########',
            '#.##...##.#',
            '#.##...##.#']
    # From the square, looking north.
    return {'o': o, 'p': p, 'v': 5, 'g': mark}
