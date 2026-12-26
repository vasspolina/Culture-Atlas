"""Tokugawa Art Museum, Nagoya (the original hall, 1935; the new wing with today's entrance, 1987).

From the west, the side visitors come from: a white entrance block that hangs over its porch under a green copper
hip-and-gable roof, and the long low galleries running south from it to a second block. Behind, to the east, stands the
original hall of 1935: white walls with a parapet, a smaller storey above it under a tiled roof, a gabled porch to the
south, and its storehouse.
Sources: OpenStreetMap's footprints and heights (from the PLATEAU city model: new wing 15.9 m, original hall 13.9 m), the GSI
aerial for the roofs, and photographs of both fronts (Wikimedia Commons, "View of Tokugawa Art Museum (1)", "Tokugawa Art
Museum New Building ac.jpg", "Tokugawa Art Museum building.jpg", "Tokugawa Art Museum Main Building ac.jpg"). Measured: the
plan and the two total heights. Estimated from the photographs: eaves, the galleries' ridge (12 m), the flat galleries (9 m)
and the storehouse (10 m; the city model says 14, with trees over it). The Hosa Library, joined to the west, is another
institution and is left out.
`along` runs east, `out` south, from the pin, which is on the new wing.
"""


def draw(h):
    s = h.site(88.6, 35.183692, 136.933189)
    part = h.part
    p = []
    # The entrance block: porch set back at the ground, the white box over it, the roof with its gable to the front.
    p.append(part(s.box(-28.5, -23.3, -36, -29.3), 0, 0.7))
    p.append(part(s.box(-26.5, -22, -36, -29.3), 0, 1.4))
    p.append(part(s.box(-20.5, 15, -37.5, -27.8), 0, 5.0))
    p.append(part(s.box(-23.3, 15, -37.7, -27.6), 5.0, 12.2))
    p.append(part(s.box(-25, 17, -39.2, -26.1), 12.2, 14.4, 1.9, 'hipped'))
    p.append(part(s.box(-20.5, 13, -36.2, -29.1), 13.2, 15.9, 2.4, 'gabled'))
    # The long galleries under one ridge, and the second block at their south end.
    p.append(part(s.box(-20.5, 8.7, -27, 32), 0, 8.8))
    p.append(part(s.box(-22, 9.9, -26.8, 32), 8.8, 12.3, 3.2, 'gabled'))
    p.append(part(s.box(-20.5, 22, 32, 44.5), 0, 9.6))
    p.append(part(s.box(-22, 23, 31.1, 45.6), 9.6, 12.0, 2.1, 'hipped'))
    p.append(part(s.box(-17.5, 18.5, 34.6, 42), 10.7, 13.6, 2.6, 'gabled'))
    # The flat-roofed galleries on the garden side, with their rooflights.
    p.append(part(s.box(9.9, 23.4, -33.1, 5.5), 0, 9.0))
    for o in (-27, -18, -9):
        p.append(part(s.box(12.5, 20.5, o, o + 5), 9.0, 9.8))
    # The original hall: the parapeted ground storey, the smaller storey and its tiled roof, the porch.
    p.append(part(s.box(11, 22.8, 9.5, 23.5), 0, 5.0))
    p.append(part(s.box(21.4, 52, 8, 25.8), 0, 7.4))
    p.append(part(s.box(21, 52.4, 7.6, 26.2), 7.4, 8.2))
    p.append(part(s.box(24, 49.5, 10, 22.5), 8.2, 10.4))
    p.append(part(s.box(22.4, 51, 8.6, 24), 10.4, 12.2, 1.6, 'hipped'))
    p.append(part(s.box(25.5, 48, 12, 20.6), 11.2, 13.9, 2.5, 'gabled'))
    p.append(part(s.box(33.6, 39.8, 26.2, 30), 0, 5.8, 2.0, 'gabled'))
    p[-1][5] = 88.6                  # its gable faces the forecourt to the south
    # The storehouse at the east end.
    p.append(part(s.ring([(53, -3.5), (65.5, -3.4), (65.5, 7.9), (63.9, 7.9), (63.8, 20.5), (62.1, 20.5), (62.1, 25.9), (53, 25.8)]), 0, 7.0))
    p.append(part(s.box(52.6, 63.5, -3.5, 26), 7.0, 10.0, 2.8, 'hipped'))
    outline = s.ring([(-23.3, -38.5), (17.7, -38.5), (17.7, -33.1), (23.4, -33.1), (23.4, 7.6), (53, 7.6), (53, -3.5), (65.5, -3.4), (65.5, 7.9), (62.1, 20.5),
                      (62.1, 25.9), (21.4, 25.7), (21.4, 23.6), (9.9, 23.5), (9.9, 31.1), (23, 31.1), (22.9, 45.3), (-20.5, 45.3), (-20.5, -26.8), (-23.3, -26.8)])
    # From the west: the gabled entrance block with its four windows over the porch, the galleries beside it.
    mark = ['...#.......',
            '..###......',
            '#######....',
            '.#####.....',
            '.#####.####',
            '.#.#.#.####',
            '.#####.#.#.',
            '.#####.####',
            '..#.#..#.#.',
            '..#.#..#.#.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 89, 'g': mark}
