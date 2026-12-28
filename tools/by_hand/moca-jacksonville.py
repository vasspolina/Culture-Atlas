"""Museum of Contemporary Art Jacksonville, 333 North Laura Street, Jacksonville, Florida.

The Western Union Telegraph Building of 1930-31 (Marsh and Saxelbye), a plain pale stone-faced block of six floors on the corner
beside James Weldon Johnson Park, flat-roofed, with a light well cut into the back that is roofed over half-way up.

Sources: the 2018 laser survey of peninsular Florida (USGS 3DEP): every height and wall line, above the pavement of Laura
Street (7.0 m above sea). OpenStreetMap way 326826328 agrees with it to about 0.5 m, so the drawing is not moved. Esri
aerial; photographs of the Laura Street front (Visit Florida, Texas Lifestyle, TripAdvisor). Dates and architects: the
museum's pages and Resident News.
Measured: walls 24.4, roof rooms 27.4 and 26.2, roof of the light well 13.8, low strip along the back wall 14.6, 12 and 3.1.
Estimated: nothing in the massing.
Left out: the shop windows and the sculpture in front, low walls and machinery on the roof, the taller library and bank
next door.

`along` runs from Laura Street back into the block (bearing 104.2), `out` runs south along the street.
"""


def draw(h):
    s = h.site(104.2, 30.3293, -81.6586)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # the block, in a U round the light well
    box(5.3, 23.6, -18.5, 14, 24.4)
    box(23.6, 33.3, -18.5, -6.1, 24.4)
    box(33.3, 35.6, -18.5, -10.5, 24.4)
    box(23.6, 33.3, 2.6, 14, 24.4)
    # roofed light well and the lower strip along the back
    box(23.6, 33.3, -6.1, 2.6, 13.8)
    box(33.3, 35.6, -10.5, -7, 12)
    box(33.3, 35.6, -7, 3.3, 14.6)
    box(33.3, 35.6, 3.3, 6.5, 12)
    box(33.3, 35.6, 6.5, 14, 3.1)
    # rooms on the roof
    box(24.5, 29, -18.5, -11.2, 27.4, 24.4)
    box(29, 35.4, -15.5, -11.2, 27.2, 24.4)
    box(25.1, 31, -10.2, -7.4, 26.2, 24.4)
    o = [(5.3, -18.5), (35.6, -18.5), (35.6, 14), (5.3, 14)]
    return {'o': [s.ring(o)], 'p': p, 'v': 130, 'g': [
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '###########',
        '#..#.#.#..#',
        '#..#.#.#..#']}
