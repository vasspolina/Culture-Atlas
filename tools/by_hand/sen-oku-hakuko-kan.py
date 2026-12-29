"""Sen-oku Hakukokan Museum, Kyoto (1970, renewed April 2025): four concrete galleries climbing in a spiral round a round hall.

Each gallery hangs over glass, brick and a few stout columns, a step higher than the last, and its roof rises to the skylight in the
middle. Years from the museum's press release, whose drawing of the south front was also used. From photographs of the south front
and the south-east corner (artagenda.jp, bijutsutecho.com) and two aerial pictures. Outlines are the city's 3D model's (Project
PLATEAU, 2025), which also gives the greatest height, 14.4 m, and the heights of the lower buildings. From the south photograph:
the first gallery 4.1 to 9.2 m, the west one 6 to 10 m, the east one 7.6 to 12.1 m at the outer edge. Estimated: the north gallery,
the inner edges of the roofs and the skylight. The second building, the store and the shed by the gate are known mostly from the
air: their eaves are guesses. The ground, which rises to the north and east, is drawn flat.
`along` runs 86.2 degrees (east), `out` runs south, to the entrance court.
"""


def draw(h):
    s = h.site(86.2, 35.0177, 135.7928)

    def gallery(pts, base, outer, inner, falls):
        return [[s.ring(pts)], base, inner, round(inner - outer, 2), 'skillion', falls, 0]

    sw, se, ne, nw = (5, 17), (3.2, 9.4), (-1, 9), (-2.4, 16.5)      # where the steps between the roofs meet the skylight
    p = [
        # South, west, north, east: each a step up.
        gallery([(-5.2, 29), (17, 29), (17, 22.6), (18.3, 22.6), se, sw], 4.1, 9.2, 12, 176.2),
        gallery([(-14.7, 4.9), (-14.7, 28.4), (-5.2, 28.4), sw, nw], 6, 10, 13, 266.2),
        gallery([(-14.2, -4.2), (10.7, -4.8), ne, nw, (-14.2, 4.9)], 6.8, 11, 13.7, 356.2),
        gallery([(10.7, -3.3), (18.5, -3.4), (18.3, 22.6), se, ne], 7.6, 12.1, 14.4, 86.2),
        h.part(s.circle(1.2, 13, 4.7, 8), 6, 13.9),
        # Under them: the brick and glass rooms, set back, and the columns of the porch.
        h.part(s.box(-13, -4, -2.6, 20), 0, 6.8),
        h.part(s.box(-4, 15.8, -2, 16), 0, 7.6),
        h.part(s.box(-4, 9, 16, 18.5), 0, 4.1),
        *[h.part(s.box(a - .7, a + .7, o - .7, o + .7), 0, t) for a, o, t in ((-3, 26, 4.1), (11.6, 26, 4.1), (15.6, 19.5, 7.6), (-12.6, 26, 6))],
        # The wing and the passage to the second building.
        h.part(s.ring([(-15.7, 4.8), (-21.4, 6.7), (-22.3, -22.6), (-15.6, -22.8)]), 0, 7.3),
        h.part(s.box(-22.4, -15.8, -26, -22.7), 0, 4.7),
        h.part(s.ring([(-9, -4.3), (-11.1, -4.3), (-11.6, -26), (-9.4, -26)]), 0, 3.1),
        # The second building.
        h.part(s.ring([(-24.6, -45), (2.4, -45.4), (2.4, -26.6), (-24, -26.8)]), 0, 5.4),
        h.part(s.box(2.4, 22.6, -42.3, -26.8), 0, 5.4),
        h.part(s.box(-25.4, 3.1, -46.2, -25.6), 5.2, 9.6, 4.2, 'hipped'),
        h.part(s.box(-8, 23.3, -43, -25.8), 5.2, 9.1, 3.7, 'hipped'),
        # The new store along the road.
        h.part(s.box(24.4, 44.2, -42.4, -28), 0, 4.8),
        h.part(s.box(37.8, 44.2, -28, -5.2), 0, 4.8),
        h.part(s.box(23.6, 45, -43.2, -27.2), 4.6, 8.2, 3.4, 'hipped'),
        h.part(s.box(37, 45, -40, -4.4), 4.6, 7.4, 2.6, 'hipped'),
        # The shed by the gate.
        h.part(s.box(-16.6, -8.9, 35.6, 60), 0, 3.6),
        h.part(s.box(-17.2, -8.3, 34.9, 60.7), 3.4, 5.8, 2.2, 'hipped'),
    ]
    o = [s.ring([(-14.7, 28.4), (-5.2, 29), (17, 29), (18.5, 22.6), (18.5, -3.4), (10.7, -4.8), (-9, -4.4), (-9.4, -25.8), (23.3, -25.8), (23.6, -27.2), (37, -27.2),
                 (37, -4.4), (45, -4.4), (45, -43.2), (-25.4, -46.2), (-25.4, -25.6), (-22.3, -22.6), (-21.4, 6.7), (-14.7, 4.9)]),
         s.box(-17.2, -8.3, 34.9, 60.7)]
    mark = ['....#......',
            '....##.....',
            '..#.####...',
            '###.######.',
            '###########',
            '##.########',
            '##.########',
            '...########',
            '.#.#....##.',
            '.#.#....##.']
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
