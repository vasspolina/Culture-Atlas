"""MUDAAC, Musee departemental d'art ancien et contemporain, 1 place Lagarde, Epinal, at the tip of an island in the Moselle.

A four-winged old house with tiled roofs round a glazed court; grey concrete blocks with flat roofs added at three of its corners in the
rebuilding of 1992; and a glass barrel vault that cuts slantwise through all of it from the square to the garden and makes the entrance.

Sources: Panoramax street views of the entrance front; OpenStreetMap for the outlines; IGN's aerial photographs and LiDAR HD. Measured, to
about half a metre: outlines, eaves (11.7 m) and ridges (13.2 m) of the old house, the concrete roofs (11 m) and the low parts, all above the
square. Estimated: the top of the vault, 15 m, from two street views (the laser passes through the glass). The ground drops some 4 m to the
river on the east; walls below the square are left out. The undercut in the north-east block is left out too.

Frame: h.site(91, 48.172785, 6.446326): `along` runs east with the old house, `out` runs south, from the square to the garden, in metres.
"""


def draw(h):
    s = h.site(91, 48.172785, 6.446326)
    P, r = h.part, s.ring

    p = [
        # old house: west, east, north and south wings, and the glass over the court
        P(r([(-17.3, -13.7), (-8.4, -14.2), (-6.9, 14.7), (-15.4, 15.3)]), 0, 13.2, 1.7, 'hipped'),
        P(r([(8.0, -15.1), (17.0, -15.6), (18.8, 12.8), (9.8, 13.5)]), 0, 13.2, 1.7, 'hipped'),
        P(r([(-13.5, -13.9), (13.0, -15.4), (13.6, -6.0), (-13.0, -4.6)]), 0, 13.0, 1.6, 'gabled'),
        P(r([(-12.0, 6.6), (14.0, 5.6), (14.6, 13.2), (-11.5, 15.0)]), 0, 13.0, 1.6, 'gabled'),
        P(r([(-8.0, -5.0), (9.0, -5.8), (9.6, 6.0), (-7.4, 6.6)]), 0, 7.0),
        # north-west block, with the round bite in its front, and its raised rooflight
        P(r([(-22.6, -32.6), (-2.2, -24.4), (-2.2, -23.0), (-1.5, -21.9), (0.2, -21.3), (1.5, -21.9), (2.2, -22.6), (5.5, -21.4), (6.3, -14.8),
             (-17.2, -13.6), (-16.4, -5.4), (-22.1, -7.7), (-24.1, -7.9)]), 0, 11.0),
        P(r([(-17.0, -23.2), (-6.4, -19.2), (-8.2, -14.6), (-18.7, -13.0), (-20.8, -13.2)]), 11.0, 12.0),
        # west side: low part and south-west block
        P(r([(-24.2, -7.8), (-22.1, -7.7), (-16.4, -5.4), (-15.9, 4.4), (-24.9, 4.4)]), 0, 6.9),
        P(r([(-24.9, 4.4), (-16.2, 4.4), (-20.5, 15.3), (-25.6, 13.4)]), 0, 11.0),
        # north-east block and the thick wall along its river side
        P(r([(17.0, -15.6), (21.1, -15.2), (31.7, -10.9), (21.8, 8.3), (18.5, 8.7)]), 0, 11.0),
        P(r([(31.7, -10.9), (33.7, -10.0), (24.3, 8.0), (21.8, 8.3)]), 0, 11.3),
        # south-east block
        P(r([(0.4, 14.2), (17.1, 13.0), (16.7, 18.1), (11.1, 28.4), (1.2, 24.2), (-0.3, 21.6), (0.4, 19.9)]), 0, 10.9),
        P(r([(16.7, 18.1), (16.4, 22.6), (13.0, 29.1), (11.1, 28.4)]), 0, 10.1),
        # glass vault, from the square to the garden
        P(r([(9.4, -20.7), (13.8, -19.0), (-2.1, 19.3), (-6.5, 17.5)]), 0, 15.0, 2.3, 'round'),
    ]
    return {
        'o': [r([(-22.6, -32.6), (-2.2, -24.4), (0.2, -21.3), (2.2, -22.6), (5.5, -21.4), (6.6, -14.7), (9.4, -20.7), (13.8, -19.0), (12.4, -15.4),
                 (21.1, -15.2), (33.7, -10.0), (24.3, 8.0), (18.9, 8.7), (19.0, 12.8), (17.1, 13.0), (16.4, 22.6), (13.0, 29.1), (1.2, 24.2),
                 (0.4, 19.9), (-6.5, 17.5), (-5.4, 14.7), (-15.4, 15.3), (-16.4, 5.4), (-20.5, 15.3), (-25.6, 13.4), (-24.1, -7.9)])],
        'p': p,
        'v': 195,
        'g': [
            '....###....',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '####.#.####',
            '#.######.##',
            '####.#.####',
            '#.######.##',
            '####.#.####',
        ],
    }
