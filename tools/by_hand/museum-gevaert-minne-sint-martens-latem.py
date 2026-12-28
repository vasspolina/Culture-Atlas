"""Municipal Museum Gevaert-Minne, Kapitteldreef 45, Sint-Martens-Latem: the painter Edgar Gevaert's house and studio.

A cream-painted brick house with three steep slate gables, a flat-roofed wing to the west, a low tiled wing to the south
and, at its end, a low exhibition hall under a rounded thatched roof. The museum was renovated in 2012 (tourist pages).

Sources: OpenStreetMap way 1075363425 (number 45;45B), its outline used as it is; Flanders' open 1 m surface and terrain
models (DHMV II, flown 2013-2015) read in this frame; the newest Flemish aerial; photographs from the south (thatched
hall in front), the east (across the meadow) and the entrance court (the municipality, Toerisme Leiestreek,
Cultuurregio Leie Schelde, WhichMuseum).
Measured: ridges 10.2, 9.4 and 9.3 m on the house, eaves about 6 m; west wing 3.7 m, its lean roof 6.7 m; south wing
ridge 5.8 m. Estimated: the thatched hall (trees hang over it in the survey): walls 1.9 m and top 4.2 m, from the
photograph with a person beside it; the small bay on the south front, 3 m. The stepped gables are left out.

Frame: origin at 51.00818, 3.619426; `along` runs at bearing 70 with the house, `out` south-south-east to the thatched hall.
"""


def draw(h):
    s = h.site(70, 51.00818, 3.619426)
    P, R = h.part, s.ring
    o = R([(-26.0, -4.1), (-26.2, 2.1), (-7.6, 2.9), (-7.6, 2.3), (-6.6, 2.4), (-6.7, 4.6), (-6.3, 5.1), (-4.4, 5.3),
           (-3.9, 4.7), (-3.7, 2.6), (-2.0, 2.7), (-0.8, 8.9), (1.9, 8.4), (3.4, 17.0), (1.9, 17.4), (2.8, 22.4),
           (4.4, 22.1), (4.8, 23.8), (6.7, 23.6), (7.1, 25.9), (5.7, 26.0), (7.9, 37.2), (13.9, 36.4), (12.3, 25.3),
           (11.3, 25.4), (10.0, 19.9), (11.4, 19.6), (10.2, 12.6), (8.5, 12.8), (7.7, 8.6), (7.5, 7.7), (10.2, 7.3),
           (9.1, 1.0), (3.8, 1.7), (4.1, -5.2), (-6.6, -6.0), (-6.5, -8.6), (-9.0, -8.7), (-9.1, -5.8), (-12.9, -5.9),
           (-13.0, -1.6), (-16.9, -1.7), (-16.8, -3.8)])
    parts = [
        # the house: the north block, the block running south from it, and the gable facing the meadow
        P(R([(-6.6, -6.0), (4.1, -5.2), (3.7, 2.7), (-6.9, 2.3)]), 0, 10.2, 4.1, 'gabled'),
        P(R([(-2.9, -2.5), (2.9, -2.9), (4.9, 7.9), (-0.8, 8.9)]), 0, 9.4, 3.3, 'gabled'),
        P(R([(2.0, 2.0), (9.1, 1.0), (10.2, 7.3), (3.1, 8.3)]), 0, 9.3, 3.6, 'gabled'),
        # the west wing: flat, with a lean roof against the house on the north, and its porch
        P(R([(-26.0, -4.1), (-16.8, -3.8), (-16.8, 2.5), (-26.2, 2.1)]), 0, 3.7),
        P(R([(-16.9, -1.7), (-6.8, -1.5), (-6.8, 2.6), (-16.8, 2.5)]), 0, 3.4),
        P(R([(-12.9, -5.9), (-6.6, -5.7), (-6.6, -0.6), (-12.9, -0.8)]), 0, 6.7, 2.3, 'gabled'),
        P(R([(-9.0, -8.7), (-6.5, -8.6), (-6.6, -5.8), (-9.1, -5.8)]), 0, 3.7),
        # the bay on the south front
        P(R([(-6.7, 2.2), (-3.7, 2.4), (-3.9, 4.7), (-4.4, 5.3), (-6.3, 5.1), (-6.7, 4.6)]), 0, 3.0),
        # the low south wing with its own small gable to the meadow
        P(R([(1.9, 8.4), (7.7, 7.4), (10.0, 20.6), (4.2, 21.7)]), 0, 5.8, 2.7, 'gabled'),
        P(R([(3.9, 13.7), (10.2, 12.6), (11.4, 19.6), (5.0, 20.7)]), 0, 5.8, 2.6, 'gabled'),
        P(R([(1.9, 17.4), (3.6, 17.1), (4.4, 22.1), (2.8, 22.4)]), 0, 2.7),
        # the flat link and the thatched hall
        P(R([(4.4, 21.6), (10.2, 20.5), (11.3, 25.4), (7.1, 26.1), (6.7, 23.6), (4.8, 23.8)]), 0, 3.2),
        P(R([(6.1, 26.0), (12.0, 25.3), (13.5, 36.0), (8.2, 36.7)]), 0, 1.9),
        P(R([(5.5, 25.8), (12.6, 25.0), (14.2, 36.8), (7.6, 37.6)]), 1.7, 4.2, 2.3, 'round'),
    ]
    g = ['.......#...',
         '......###..',
         '...#.#####.',
         '..#####.###',
         '..#########',
         '..###.#.#.#',
         '..#########',
         '.#####.#.##',
         '###########',
         '#.#.#.#####',
         '#.#.#.#####']
    return {'o': [o], 'p': parts, 'v': 312, 'g': g}
