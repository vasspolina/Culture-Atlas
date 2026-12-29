"""Sagawa Art Museum, Moriyama (March 1998), and its Raku Kichizaemon annexe (September 2007), by Takenaka Corporation.

Two long halls under great gabled roofs stand side by side in a sheet of water, joined by two flat-roofed links; a hipped tea house
stands in the water to the east, over galleries that are all underground. Dates, designer, site plan and section come from the
builders' federation sheet on the annexe (nikkenren.com, 13-004); photographs of the south hall and its colonnade from
walkerplus.com, the tea house from the same sheet, and two aerial pictures. The roofs and links are OpenStreetMap's outlines, which
fit the plan; the walls set back under them are the plan's. From the section: the halls' eaves about 3.5 m, the tea house 2.2 m
at the eaves and 5.1 m at the ridge. Estimated: the halls' ridges, 13.2 m (from the shadows in the aerial pictures and the photograph
of the gable), the number of columns, the ticket pavilion's heights. A newer store behind the north hall is not drawn.
`along` runs 104.9 degrees (east), `out` runs south, over the water to the avenue. The water is not drawn.
"""


def draw(h):
    s = h.site(104.9, 35.1091, 135.9461)
    p = [
        # South hall: walls and roof.
        h.part(s.box(-33.2, 54.8, 1.4, 23), 0, 3.6),
        h.part(s.box(-45, 58.5, -1.4, 28.9), 3.4, 13.2, 9.6, 'gabled'),
        # North hall.
        h.part(s.box(-57, 38.8, -43.7, -19), 0, 3.6),
        h.part(s.box(-61, 42.3, -46.2, -16), 3.4, 13.2, 9.6, 'gabled'),
        # The two links.
        h.part(s.box(-24.4, -17.9, -19, 1.4), 0, 3),
        h.part(s.box(-26.6, -15.6, -16.1, -1.4), 3, 3.4),
        h.part(s.box(15.4, 30.1, -19, 1.4), 0, 3),
        h.part(s.box(13.2, 31.8, -16.1, -1.4), 3, 3.4),
        # The covered way to the annexe.
        h.part(s.box(57, 82, 1.4, 4.4), 2.7, 3),
        *[h.part(s.box(a, a + .4, 1.8, 4), 0, 2.7) for a in (62, 70, 78)],
        # The tea house.
        h.part(s.box(92.6, 101.4, 29, 49), 0, 2.3),
        h.part(s.box(89.8, 104, 26, 52), 2.1, 5.1, 2.8, 'hipped'),
        # The ticket pavilion.
        h.part(s.ring([(-84.4, 42.9), (-76.5, 37.9), (-65.3, 55.4), (-73.2, 60.3)]), 2.6, 4.2, 1.4, 'gabled'),
        h.part(s.ring([(-81.9, 43.2), (-77.2, 40.2), (-73.8, 45.5), (-78.5, 48.5)]), 0, 2.6),
        h.part(s.ring([(-75, 54), (-70.3, 51), (-67.2, 55.9), (-71.9, 58.9)]), 0, 2.6),
    ]
    # The colonnade along the water and at the west end.
    p += [h.part(s.circle(-42.6 + 4.4 * i, 26, .45, 8), 0, 4.3) for i in range(23)]
    p += [h.part(s.circle(-42.6, o, .45, 8), 0, t) for o, t in ((19, 8), (8.5, 8), (1.5, 4.3))]
    o = [s.ring([(-61, -46.2), (42.3, -46.2), (42.3, -16), (31.8, -16), (31.8, -1.4), (58.5, -1.4), (58.5, 28.9), (-45, 28.9), (-45, -1.4), (-26.6, -1.4), (-26.6, -16), (-61, -16)]),
         s.box(89.8, 104, 26, 52)]
    mark = ['...#######.',
            '..#.#######',
            '.#...######',
            '#.....#####',
            '###########',
            '..#.#.#.#.#',
            '..#.#.#.#.#',
            '...........',
            '###.###.###']
    return {'o': o, 'p': p, 'v': 52, 'g': mark}
