"""Museo Novecento, Piazza Santa Maria Novella 10, Florence: the former hospital of San Paolo dei Convalescenti, later the Leopoldine schools. A
loggia of ten arches on the square, added in the second half of the 15th century (brunelleschi.imss.fi.it), one storey of windows above it, a raised
attic behind its left end, and a cloister of two storeys behind its right half.

Measured, from Tuscany's open data: the plan (building survey of 2011, laid over the 2019 aerial) and the roofs (2021 1 m surface model). Heights
count from the street before the loggia, 46.2 m above the sea: front range 16.0 at the front wall and 17.5 at its ridge; attic 19.2 to 19.9;
terrace behind the middle 14.7; cloister wings 9.8 to 10.6 at the court and 12.6 to 13.0 at their ridges.
Photographs seen: the front straight on (museonovecento.it), from the square on both sides (italia.it, nanopress.it, whichmuseum.com,
florenceinferno.com), and the cloister (artribune.com, artsupp.com).
Scaled from the straight-on photograph: the loggia's floor (0.8), the springing of the arches (5.8) and their crowns (8.5).
Estimated: the thickness of the arcade, and that both ends of the loggia are walled; no photograph seen shows the end on Via Palazzuolo.
Taken as the museum's: the range on the square and the four wings round the cloister. The ranges further back, on the rear street, and those on Via
Palazzuolo are left out: no source seen says who uses them.
Not drawn: the bell gable over the cloister. The arches are stepped, as the page draws no curved openings.

Frame: h.site(310.5, 43.77291, 11.24889): `along` runs north-west with the front, `out` north-east to the square; the front faces `out`.
"""


def draw(h):
    s = h.site(310.5, 43.77291, 11.24889)
    L, R, B, F = -40.1, 20.4, 10.9, 17.1          # ends of the front, back and front of the loggia
    bay = (R - L) / 10

    def lean(ring, high, low, falls, base=0):
        q = h.part(s.ring(ring), base, high, high - low, 'skillion')
        q[5] = falls
        return q
    parts = [
        h.part(s.box(L, R, B, F), 0, .8),                                                                    # loggia floor
        h.part(s.box(L, L + .5, B, F - .7), .8, 8.5), h.part(s.box(R - .5, R, B, F - .7), .8, 8.5),          # its end walls
        lean([(L, B), (R, B), (R, F), (L, F)], 17.5, 16, 40.5, 8.5),                                         # storey over the loggia
    ]
    for i in range(11):                                                                                      # columns and arches
        a = L + i * bay
        for half, z0, z1 in ((.35, .8, 6.8), (.75, 6.8, 7.7), (1.6, 7.7, 8.5)):
            parts.append(h.part(s.box(max(L, a - half), min(R, a + half), F - .7, F), z0, z1))
    parts += [
        h.part(s.ring([(-41, 5.5), (-34.9, 4.6), (-34, B), (L, B)]), 0, 16.2),                               # corner of Via Palazzuolo
        h.part(s.ring([(-34.9, 4.5), (-16.1, 3.5), (-15.5, B), (-34, B)]), 0, 19.9, .7, 'hipped'),           # attic
        h.part(s.ring([(-16.1, 6.5), (-7, 6.5), (-6.3, B), (-15.5, B)]), 0, 15),
        lean([(-7, 5.5), (1.7, 5.8), (1.8, B), (-6.3, B)], 17.3, 16.3, 220.5),
        h.part(s.ring([(1.7, 5.8), (6.8, 5.8), (6.8, 4), (16.5, 4), (16.5, B), (1.8, B)]), 0, 14.7),         # terrace
        lean([(16.5, 4), (26.8, 4), (31, 10.1), (R, 10.2), (R, B), (16.5, B)], 11.6, 9.8, 220.5),            # cloister, side of the square
        lean([(-6.6, 5.5), (-2, 5.6), (-2, -33.8), (-7.6, -33.2), (-7.3, -19.2)], 13, 11.8, 130.5),
        lean([(-2, 5.6), (6.8, 5.8), (6.7, -13.3), (.7, -19.4), (1.1, -34.1), (-2, -33.8)], 13, 10.3, 310.5),   # wing left of the court
        lean([(6.7, -13.3), (26, -13.4), (31.5, -19.4), (.7, -19.4)], 12.6, 9.8, 40.5),                      # wing at the back
        lean([(.7, -19.4), (31.5, -19.4), (31.5, -26.2), (.9, -26.6)], 12.6, 11.2, 220.5),
        lean([(26, -13.4), (31.5, -19.4), (31.6, -12.6), (31, 10.1), (26.8, 4)], 12.8, 10.6, 130.5),         # wing right of the court
    ]
    return {
        'o': [s.ring([(L, F), (R, F), (R, 10.2), (31, 10.1), (31.6, -12.6), (31.5, -26.2), (.9, -26.6), (1.1, -34.1), (-7.6, -33.2), (-7.3, -19.2), (-6.8, 6.5),
                      (-16, 6.5), (-16.1, 3.5), (-34.9, 4.5), (-41, 5.5)]),
              s.ring([(6.8, 4), (6.7, -13.3), (26, -13.4), (26.8, 4)])],
        'p': parts,
        'v': 220,
        'g': ['.####......',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '##.##.##.##',
              '#..#...#..#',
              '#..#...#..#',
              '#..#...#..#'],
    }
