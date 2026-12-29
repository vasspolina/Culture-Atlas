"""Portadown Town Hall Theatre, 15-17 Edward Street, Portadown, Northern Ireland, by Robert and Thomas Roe (1890): a red
brick street front of two storeys under two broad gables with a stone-topped attic over the door between them, a low
flat-roofed addition on its north side, and behind it the hall under one slate roof, the fly tower of 1990 and the
back stage.

Sources: a photograph of the street front from the south-west (Armagh I); the ground and first floor plans in the
council's visitor guide; the outline in OpenStreetMap (way 1416071692); Esri's satellite pictures of 2019 and 2020,
taken from two different angles. Measured: the outline; the split of the front (gables 7.6 m wide, door bay 3 m, the
addition 6.2 m) from the plans, scaled to it. Worked out from the perspective of the photograph: cornice 8.2 m, gables
11.5 m. From the lean of the roofs in the satellite pictures, so to 1 or 2 m only: the hall's eaves (level with the
front) and ridge, 12 m. A guess: the fly tower's height, 14.5 m; the pictures put it clearly above the hall's ridge.
How the two front roofs join behind the attic could not be seen well and is simplified.

Frame: h.site(162) at the pin: `along` runs south-south-east down Edward Street, `out` runs west towards the street,
in metres.
"""


def draw(h):
    s = h.site(162)
    P = h.part
    B = s.box

    def gabled(a0, a1, o0, o1, eave, ridge):
        q = P(B(a0, a1, o0, o1), 0, ridge, ridge - eave, 'gabled')
        q[6] = 1 if abs(a1 - a0) > abs(o1 - o0) else 0      # the ridge runs back from the street
        return q

    p = [
        gabled(-11.0, -3.2, -18.0, -4.8, 8.2, 11.5),
        gabled(-0.4, 7.2, -18.0, -4.8, 8.2, 11.5),
        P(B(-3.2, -0.4, -18.0, -5.2), 0, 8.6),
        P(B(-3.3, -0.3, -5.4, -4.7), 0, 11.0),             # attic over the door
        P(B(-17.2, -11.0, -18.0, -5.3), 0, 6),             # north addition
        gabled(-7.2, 5.8, -32.0, -18.0, 8.2, 12.0),        # hall
        P(B(-7.2, 5.8, -39.5, -32.0), 0, 14.5),            # fly tower
        P(B(-7.2, 5.8, -49.5, -39.5), 0, 8.5),             # back stage
    ]
    return {
        'o': [s.ring([(-17.2, -18.0), (-7.2, -18.0), (-7.2, -49.5), (5.8, -49.5), (5.8, -18.0), (7.2, -18.0), (7.2, -4.8), (-17.2, -4.8)])],
        'p': p,
        'v': 45,   # from Edward Street, the front with its two gables, the hall running back
        'g': [
            '...........',
            '..#.....#..',
            '.###.#.###.',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
