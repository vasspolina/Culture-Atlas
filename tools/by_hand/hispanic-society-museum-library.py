"""Hispanic Society Museum & Library, Audubon Terrace, 613 West 155th Street, New York (Charles P. Huntington, 1908, with
later additions): the main building on the south of the terrace, the North Building across the court with the El Cid
monument, and the East Building at Broadway, once the Museum of the American Indian.

Footprints are OpenStreetMap's, and so are two heights (main building 18.3 m, East Building 15.7 m), which come from the
city's survey. The roofs are measured from an aerial photograph (Esri World Imagery, 0.14 m to the pixel). Cornices are
scaled from photographs on Wikimedia Commons: the North Building behind El Cid (Hispanic Society of America -
Exterior.jpg), the main front (HispanicSocietyofAmerica.jpg) and the 155th Street side (Upper Manhattan Jul 2026 129.jpg).
The monument, the screen walls beside the North Building and the East Building's cornice are estimates. The sunken court
is drawn level. The other museums and the college on the terrace are left out.
`q` takes pixels of the aerial turned square to the street: `along` runs down 155th Street to Broadway (bearing 119.3),
`out` runs from 156th Street to 155th.
"""


def draw(h):
    s = h.site(119.3, 40.8334, -73.9465)
    m = 130 / 900

    def q(a0, a1, o0, o1):
        return s.box(a0 * m, a1 * m, o0 * m, o1 * m)

    part = h.part
    p = [
        # The main building: one long block with a cornice, and a different roof over each of its three stretches.
        part(q(-266, 159, -3, 130), 0, 13.4),
        part(q(-268, 161, -6, 134), 13.4, 14.4),
        part(q(-262, -160, 11, 109), 14.4, 17.0, 2.6, 'gabled'),
        part(q(-156, 44, 36, 124), 14.4, 18.3, 3.9, 'hipped'),
        part(q(-145, 25, 6, 36), 14.4, 15.2),
        part(q(58, 136, 28, 86), 14.4, 17.0, 1.6, 'hipped'),
        part(q(44, 50, 0, 126), 14.4, 15.4),
        # The entrance: a columned bay under a pediment, with its steps.
        part(q(-82, -68, -21, -3), 0, 12.6),
        part(q(-36, -22, -21, -3), 0, 12.6),
        part(q(-68, -36, -12, -3), 0, 12.6),
        part(s.circle(-61 * m, -17 * m, 0.5, 12), 1.6, 12.6),
        part(s.circle(-43 * m, -17 * m, 0.5, 12), 1.6, 12.6),
        part(q(-66, -38, -34, -12), 0, 1.6),
        part(q(-84, -20, -23, 44), 12.6, 16.6, 2.6, 'gabled'),
        # The North Building, with a screen wall to each side along 156th Street.
        part(q(-166, 57, -290, -237), 0, 12.6),
        part(q(-170, 61, -292, -233), 12.6, 13.6),
        part(q(-166, 57, -290, -237), 13.6, 15.4, 1.8, 'hipped'),
        part(q(-266, -166, -291, -285), 0, 9.0),
        part(q(57, 148, -291, -285), 0, 9.0),
        part(q(-270, -262, -291, -240), 0, 9.0),
        # El Cid on his pedestal in the court between them.
        part(s.circle(-62 * m, -190 * m, 5.0, 8), 0, 0.9),
        part(q(-77, -47, -198, -182), 0.9, 4.9),
        part(q(-75, -49, -194, -186), 5.9, 7.4),
        part(q(-73, -69, -193, -187), 4.9, 5.9),
        part(q(-55, -51, -193, -187), 4.9, 5.9),
        part(q(-65, -59, -193, -187), 7.4, 9.2),
        # The East Building: a flat-roofed half beside the main one, and the Broadway half under a low hipped deck.
        part(q(160, 421, -2, 126), 0, 12.6),
        part(q(159, 423, -4, 128), 12.6, 13.5),
        part(q(268, 419, 0, 124), 13.5, 15.7, 2.2, 'mansard'),
        part(q(228, 268, 54, 124), 13.5, 14.6),
        part(q(252, 266, 4, 20), 13.5, 17.0),
    ]
    main = q(-268, 423, -5, 131)
    north = q(-170, 61, -292, -233)
    # The entrance front: a pediment on columns in the middle of the long colonnade.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '...#####...']
    return {'o': [main, north], 'p': p, 'v': 232, 'g': mark}
