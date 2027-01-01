"""Centro Nacional Chega!, Dili: the former Comarca Balide, the prison the Portuguese government built in 1963, restored in
2003 for the truth commission (CAVR) and since 2017 the national memory centre and its museum.

One storey throughout: four wings round a square, a cross wing that parts a garden court (south) from the prison court
(north), and a block in the prison court under a pyramid roof with a lower roof round it.

Sources: OpenStreetMap's outline with its two courts (way 1001291983, named Centro Nacional Chega); Esri's aerial photograph;
photographs of the courts and wings (tripadvisor's Comarca Balide Prison page, alamy, sejarahlintasbatas.org, through image
search). Read from the photographs: one storey, eaves about 4 m (twice a door), low metal roofs. Estimated: the ridge
heights (5.5 m) and everything about the block in the court (eaves 4 m, top 6.2 m, the lower roof round it at 3.2 m), which is
seen only from above.

Frame: h.site(98, -8.5653392, 125.5777097): `along` runs east by south with the north and south wings, `out` runs south by
west, in metres.
"""


def draw(h):
    s = h.site(98, -8.5653392, 125.5777097)
    P = h.part
    p = [
        P(s.box(-22.4, -12.7, -25.0, 25.0), 0, 5.5, 1.5, 'hipped'),     # west wing
        P(s.box(12.3, 22.4, -25.0, 32.1), 0, 5.5, 1.5, 'hipped'),       # east wing, on the street
        P(s.box(-22.4, 22.4, -25.0, -19.5), 0, 5.5, 1.5, 'hipped'),     # north wing
        P(s.box(-17.6, 22.4, 22.8, 32.1), 0, 5.5, 1.5, 'hipped'),       # south wing
        P(s.box(-17.0, 17.0, 5.2, 13.0), 0, 5.5, 1.5, 'hipped'),        # cross wing between the courts
        P(s.box(-12.7, 12.3, -15.5, 5.2), 0, 3.2),                      # low roof round the block in the prison court
        P(s.box(-8.4, 8.3, -11.7, 5.2), 0, 6.2, 2.2, 'pyramidal'),      # the block
    ]
    return {
        'o': [s.ring([(-22.4, -25.0), (22.4, -25.0), (22.4, 32.1), (-17.6, 32.1), (-17.6, 25.0), (-22.4, 25.0)])],
        'p': p,
        'v': 278,
        'g': [
            '...........',
            '....###....',
            '..#######..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
