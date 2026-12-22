"""Peggy Guggenheim Collection, Palazzo Venier dei Leoni on the Grand Canal, Dorsoduro, Venice (Lorenzo Boschetti,
begun 1749 for the Venier family and left unfinished at its ground storey; Peggy Guggenheim's home from 1949, a
museum since 1980).

Only the base of Boschetti's palace was ever built: a long, low front of white Istrian stone on the canal, two blocks
with three arched windows each and a flat roof edged with hedges in planters, either side of a recessed middle where
two piers and a shallow loggia stand behind the water terrace (the terrace with the stone lions, the steps and the
mooring poles). The garden lies behind, to the south. OpenStreetMap outlines the palace well (way 313876769, "Palazzo
Venier dei Leoni": the two forward blocks and the recessed middle) but gives it no height; the water terrace is mapped
as a paved area between two low walls, and the gallery wing east of the garden (the Barchessa) as an unnamed building
joined to the palace's back corner. The massing was read from two photographs taken from the canal (Wikimedia
Commons, "Venice, Canal Grande, Dorsoduro, Plzo Venier dei Leoni (Guggenheim Coll.).jpg" and "Palazzo Venier dei
Leoni (Peggy Guggenheim Collection), Venice (37100733803).jpg").

Published: nothing in metres. Plan positions are taken from the mapped outlines. Estimated from the photographs,
scaled by the 14 m width of each block: the blocks 6.2 m above the fondamenta (about 7.2 m above the water), the
planters 0.7 m above them, the recessed middle and its loggia 5.2 m, the piers 1.4 m wide, the water terrace 1.0 m.
Estimated without a view of it: the Barchessa at 4.5 m. The garden cafe pavilion and the houses on the west side of
the garden are left out.

`along` runs east, with the canal front (bearing 90, the front itself turns about 3 degrees off it); `out` runs south,
away from the canal, so the canal front is at out = -12 to -14 and the garden at out = 2 to 26. The origin is the pin,
which stands on the recessed middle of the palace.
"""

BLOCK = 6.2      # the two blocks on the canal
MIDDLE = 5.2     # the recessed middle and its loggia


def draw(h):
    s = h.site(90)
    P = h.part

    def r(pts):                     # points in metres east, north of the pin
        return s.ring([(e, -n) for e, n in pts])

    west = [(-20.4, -0.8), (-20.0, 5.9), (-19.6, 13.9), (-10.1, 13.3), (-5.7, 13.1), (-6.1, 6.6), (-6.0, -1.5)]
    east = [(6.0, -2.0), (13.9, -2.4), (16.7, -2.5), (16.7, -0.6), (17.9, -0.6), (18.0, 2.9), (21.2, 2.9),
            (21.4, 11.9), (6.6, 12.4), (6.2, 5.9)]
    middle = [(-6.0, -1.5), (-3.9, -1.6), (-3.8, -0.1), (2.4, -0.4), (2.3, -1.9), (6.0, -2.0), (6.1, 3.6),
              (-6.0, 4.2)]
    loggia = [(-6.0, 4.2), (6.1, 3.6), (6.2, 5.9), (0.2, 6.2), (-6.1, 6.6)]
    terrace = [(-10.1, 13.3), (-10.0, 15.0), (-9.9, 17.2), (-6.9, 19.3), (-0.6, 19.0), (2.2, 18.8), (9.6, 18.4),
               (11.8, 16.1), (11.6, 14.0), (11.6, 12.1), (6.6, 12.4), (6.2, 5.9), (0.2, 6.2), (-6.1, 6.6),
               (-5.7, 13.1)]
    barchessa = [(13.9, -2.4), (16.7, -2.5), (16.7, -1.7), (19.9, -1.8), (19.7, -5.5), (20.7, -5.6), (20.6, -7.5),
                 (19.9, -18.8), (13.0, -18.7)]

    parts = [
        P(r(west), 0, BLOCK),
        P(r(east), 0, BLOCK),
        # the hedges in planters along the roof edge of each block
        P(r([(-19.9, 11.8), (-6.0, 11.1), (-5.9, 12.6), (-19.8, 13.4)]), BLOCK, BLOCK + 0.7),
        P(r([(6.6, 10.6), (21.0, 10.4), (21.0, 11.4), (6.6, 11.9)]), BLOCK, BLOCK + 0.7),
        P(r(middle), 0, MIDDLE),
        # the loggia: a roof slab on two piers, open below
        P(r(loggia), MIDDLE - 0.8, MIDDLE),
        P(r([(-2.4, 5.9), (-1.0, 5.8), (-1.0, 6.5), (-2.4, 6.6)]), 0, MIDDLE - 0.8),
        P(r([(1.1, 5.7), (2.5, 5.6), (2.5, 6.2), (1.1, 6.3)]), 0, MIDDLE - 0.8),
        # the water terrace with its balustrade, in front of the middle and out into the canal
        P(r(terrace), 0, 1.0),
        # the Barchessa, the gallery wing on the east side of the garden
        P(r(barchessa), 0, 4.5),
    ]
    # one ring for the ground the palace covers, as mapped
    pal = [(21.2, 2.9), (18.0, 2.9), (17.9, -0.6), (16.7, -0.6), (16.7, -2.5), (13.9, -2.4), (2.3, -1.9),
           (2.4, -0.4), (-3.8, -0.1), (-3.9, -1.6), (-20.4, -0.8), (-20.0, 5.9), (-19.6, 13.9), (-5.7, 13.1),
           (-6.1, 6.6), (0.2, 6.2), (6.2, 5.9), (6.6, 12.4), (21.4, 11.9)]
    outline = [r(pal), r(barchessa)]
    return {
        'o': outline,
        'p': parts,
        'v': 183,
        'g': [
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '###########',
            '..#######..',
        ],
    }
