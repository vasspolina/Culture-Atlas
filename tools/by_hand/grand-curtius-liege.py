"""Grand Curtius, Liege: the palace of Jean Curtius on the quay (about 1597 to 1610) and the houses joined to it as one
museum: the Residence Curtius, the Hotel de Brahy, the Hotel de Hayme de Bomal, the Hotel de Wilde and the new wings.

Measured: the outlines are OpenStreetMap's; the tops are read from the surface model of Wallonia (SPW, MNS 2021-2022,
50 cm), taken from the level of the quay: palace ridge 28.5 m, its tower 32 m, Hayme de Bomal 22 m, the ranges on
Feronstree 15 m. Estimated from the photographs of the museum's own building page and 365.be: the eaves (the
palace's 19 m), the shape of the roofs, the height of the glass galleries (the surface model gives about 5 m).
Left out: the houses at 9, 10 and 11 quai de Maestricht and the small glazed sheds behind them, which the museum's plan
does not count as its own.
`along` runs east-north-east with the quay, `out` runs south to the Meuse; the origin is the pin.
"""


def draw(h):
    s = h.site(80, 50.6471, 5.58357)
    p = []

    def r(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))
    # The palace: a tall brick block under a steep hipped roof, with its square tower on the west side.
    r([(26.2, 8.2), (51.3, 11.4), (49.2, 30.6), (24.6, 27.8)], 0, 28.5, 9.5, 'hipped')
    r([(26.0, 14.8), (31.6, 15.5), (31.0, 21.0), (25.3, 20.3)], 0, 31.4)
    r([(25.7, 14.4), (32.0, 15.2), (31.3, 21.4), (24.9, 20.6)], 31.4, 32.2)
    # The gate range beside it on the quay, and the west range of its yard.
    r([(18.4, 21.5), (24.7, 21.6), (24.4, 27.8), (13.4, 26.5), (13.3, 21.5)], 0, 11.5, 3.5, 'gabled')
    r([(13.3, 5.3), (18.2, 5.2), (18.4, 21.5), (13.3, 21.5)], 0, 10, 2.5, 'gabled')
    # The Hotel de Wilde: a house on the quay with two short wings behind.
    r([(-1.2, 21.4), (13.3, 20.6), (13.4, 26.5), (-1.0, 25.9)], 0, 14.5, 4.5, 'gabled')
    r([(9.7, 5.5), (13.3, 5.3), (13.3, 20.6), (9.8, 20.6)], 0, 8.5)
    r([(-3, 3.9), (2.4, 3.6), (3.2, 9.4), (3.6, 16.8), (2.2, 16.9), (2.4, 21.3), (-1.2, 21.4), (-1.9, 12.8)], 0, 8.5)
    # Residence Curtius: the long range on the rue du Mont-de-Piete, then the low gallery down to the palace.
    r([(39.4, -37.4), (47.8, -39.3), (49.1, -30.6), (50.4, -6.2), (42.3, -6.0)], 0, 15, 4, 'gabled')
    r([(46.0, -6.1), (52.1, -6.3), (51.5, 11.4), (44.8, 10.5)], 0, 5.5)
    # Feronstree: the plain new front, the Hotel de Brahy, and the entrance wing.
    r([(22.5, -33.6), (39.4, -37.4), (40.5, -29.9), (24.1, -26.1)], 0, 15, 4, 'gabled')
    r([(11.2, -31.1), (22.5, -33.6), (24.1, -26.1), (12.5, -23.4)], 0, 15.5, 4.5, 'gabled')
    for a in (13.4, 16.9, 20.4):
        o = -30.6 - 0.22 * (a - 12)
        r([(a - .8, o - .2), (a + .8, o - .5), (a + 1.2, o + 1.8), (a - .4, o + 2.1)], 11, 14)
    r([(-4.8, -28.1), (11.2, -31.1), (12.5, -23.4), (1.3, -22.0), (-4.8, -21)], 0, 14, 3, 'gabled')
    r([(-33.4, -23.3), (-30, -23.9), (-4.8, -28.1), (-4.8, -17.7), (-28.4, -14.1), (-31.9, -13.6)], 0, 15, 4, 'gabled')
    # The wing between the two courts, its cross wing, and the block at the end of it.
    r([(-4.8, -21), (1.3, -22), (2.7, -5.6), (2.9, -3.8), (-3.2, -4.6)], 0, 15.5, 4, 'gabled')
    r([(-3.2, -4.6), (2.9, -3.8), (13.6, -4.6), (13.3, 2.8), (2.4, 3.6), (-3.0, 3.9)], 0, 15.5, 4.5, 'gabled')
    r([(13.7, -5.3), (19.8, -5.2), (19.5, 4.6), (18.2, 5.2), (13.3, 5.3)], 0, 14)
    # The glass galleries across the garden.
    r([(13.6, -6.4), (12.5, -23.4), (16.8, -24.3), (18.1, -6.7)], 0, 5)
    r([(19.8, -6.7), (42.2, -6.6), (45.9, -6.1), (45.8, -2.5), (19.7, -2.6)], 0, 5)
    r([(2.7, -5.6), (13.6, -6.4), (13.6, -4.6), (2.9, -3.8)], 0, 5)
    # The Hotel de Hayme de Bomal round its court, and the glass stair box against it.
    r([(-56.1, -17.8), (-37.4, -22.4), (-37.3, -13.8), (-31.9, -13.6), (-31.4, -9.6), (-42.2, -9.3), (-54.8, -9.7)], 0, 20.5, 5, 'mansard')
    r([(-54.8, -9.7), (-42.2, -9.3), (-43.8, -7.2), (-44.1, 9.0), (-42.2, 10.7), (-55, 10.3), (-56.9, 2.4), (-53.8, 1.6), (-53.9, -5.6)], 0, 22, 7, 'hipped')
    r([(-55, 10.3), (-42.2, 10.7), (-28.8, 10.8), (-29.1, 25.2), (-51.7, 25.1), (-53.9, 15.3)], 0, 22, 7, 'hipped')
    r([(-37.4, -22.4), (-33.4, -23.3), (-31.9, -13.6), (-37.3, -13.8)], 0, 18.5)
    o = [s.ring([(-56.1, -17.8), (-37.4, -22.4), (-30, -23.9), (11.2, -31.1), (47.8, -39.3), (49.1, -30.6), (52.1, -6.3), (51.5, 11.4),
                 (49.2, 30.6), (24.4, 27.8), (13.4, 26.5), (-1.0, 25.9), (-1.9, 12.8), (-3.2, -4.6), (-4.8, -17.7), (-28.4, -14.1),
                 (-31.9, -13.6), (-31.4, -9.6), (-42.2, -9.3), (-43.8, -7.2), (-44.1, 9.0), (-42.2, 10.7), (-28.8, 10.8),
                 (-29.1, 25.2), (-51.7, 25.1), (-55, 10.3), (-56.9, 2.4), (-53.8, 1.6), (-54.8, -9.7)])]
    # Its mark: the palace from the Meuse, the tower at its left shoulder.
    mark = ['.##........',
            '.##.####...',
            '.########..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.']
    # Seen from the river.
    return {'o': o, 'p': p, 'v': 350, 'g': mark}
