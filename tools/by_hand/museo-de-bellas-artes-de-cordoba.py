"""Museo de Bellas Artes de Cordoba, plaza del Potro 1, Cordoba: the former Hospital de la Caridad, round a planted court.

Along the square, on the west, stand the hospital's church under a pitched roof behind a lower ochre wall, and to its right a taller
front with a stone doorway and a row of five arched windows, built by Francisco Javier Luque in the late 1920s and enlarged in the
1930s; its passage leads to the court. A second wing closes the court to the north, and a higher block with flat terraces
and a raised pitched roof stands at the north-east corner.

Sources: photographs of the front (Nomads Travel Guide, Oway Tours), M. D. Garcia Ramos's article in Ars Bilduma 8 (2018) with the plans of
1942, the national aerial, lidar and cadastre. Measured: outlines; church ridge 11.2 m, north wing 10.2, terraces of the
north-east block 10.4 and 9.7, its roof 14.0. Estimated: eaves, the wall before the church (7.6), the tall front (10.2 rising to 11.5).
Left out: roof plant and the rest of the south side, which is the Museo Julio Romero de Torres and that painter's family house.

Frame: h.site(90) at 37.88125, -4.774778: `along` runs east, `out` south, in metres.
"""


def draw(h):
    s = h.site(90, 37.88125, -4.774777777)
    P, r = h.part, s.ring
    front = P(r([(-4.9, 7.7), (0.9, 5.4), (4.7, 16.2), (-1.5, 17.5)]), 0, 11.5, 1.3, 'skillion')
    front[5] = 249
    ne = [(8.6, -38.9), (13.3, -38.9), (16.9, -39.2), (22.6, -40), (24.1, -39.3), (24.5, -36.4), (25, -30.2), (25.4, -26.7), (26.6, -20.5), (10, -20.5), (9.6, -24.4)]
    p = [
        # the church: the wall on the square, then the nave
        P(r([(-14, -14.8), (-12.4, -15.4), (-3.4, 7), (-4.9, 7.7)]), 0, 7.6),
        P(r([(-12.6, -14.6), (-3.5, 7.1), (4.6, 4), (-3.4, -13.4)]), 0, 11.2, 2.7, 'gabled'),
        front,
        # the north wing and the block at its end
        P(r([(-15.1, -17.5), (9.8, -24.4), (12.8, -15.4), (-12.4, -11.6)]), 0, 10.2, 2, 'gabled'),
        P(r(ne), 0, 10.4),
        P(r([(10, -20.5), (26.6, -20.5), (29.3, -16.9), (18.3, -15.1), (18.3, -14.5), (12.9, -13.5)]), 0, 9.7),
        P(r([(12.6, -35.8), (22.2, -36.4), (23, -22.2), (13, -21.4)]), 10.4, 14, 1.6, 'gabled'),
    ]
    o = [(-15.1, -17.5), (9.6, -24.4), (8.6, -38.9), (13.3, -38.9), (16.9, -39.2), (22.6, -40), (24.1, -39.3), (24.5, -36.4), (25, -30.2),
         (25.4, -26.7), (26.6, -20.5), (29.3, -16.9), (18.3, -15.1), (18.3, -14.5), (12.9, -13.5), (12.6, -15.4), (-2.4, -11.4), (4.9, 4.5), (0.9, 5.4), (4.7, 16.2), (-1.5, 17.5)]
    return {'o': [r(o)], 'p': p, 'v': 62, 'g': [
        '.....######',
        '.....#.#.#.',
        '.....######',
        '.....######',
        '######.##.#',
        '######.##.#',
        '#..#..#####',
        '#..#..##.##',
        '#..#..#..##',
        '#..#..#..##']}
