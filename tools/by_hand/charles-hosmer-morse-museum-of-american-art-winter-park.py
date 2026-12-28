"""Charles Hosmer Morse Museum of American Art, 445 North Park Avenue, Winter Park, Florida.

A long cream-walled block on Park Avenue, flat-roofed behind its parapets, with a tile-roofed cross wing rising over the
entrance and a small tile-capped tower at the Canton Avenue corner. Behind it a higher tiled wing and flat blocks run west
round a planted court, which a low tiled gallery closes on the north.

Sources: the 2018 laser survey of peninsular Florida (USGS 3DEP): every height and wall line, above the Park Avenue
pavement (28.3 m above sea), moved 1 m west to sit on the map. OpenStreetMap way 676699972 agrees except on the south,
where the survey and the aerial both put the wall about 2 m further out. Esri aerial; photographs of the Park Avenue
front, the corner tower and the north wall (Orlando Meeting, Family Destinations Guide, Road Trip Owl).
Measured: parapets 7.7 (north block), 8.3 and 9.0 (street block), 10.2 (south-west block), 6.6 (court block); tiled
ridges 11.6, 11.8 and 11.2; corner tower 10.8; court gallery 5.2.
Estimated: nothing in the massing; the corner tower's roof is drawn as a plain low pyramid.
Left out: the open pergola and walls of the small south court, roof machinery, awnings.

`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(89.4, 28.6009, -81.35141)
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # north block
    box(-14, 20.2, -28.1, -13, 7.7)
    box(-17.3, -14, -18.5, -13, 7.7)
    # tiled cross wing over the entrance, and the low tiled gallery of the court behind it
    box(0.2, 21, -13, -6.8, 11.6, 1.0, 'gabled')
    box(-31.5, 0.2, -13, -6.8, 5.2, 1.0, 'gabled')
    # street block, with its sunk roof
    box(7, 20.2, -6.8, 22, 8.3)
    box(1, 7, -6.8, 4, 8.3)
    box(1.8, 7, 4, 14.3, 5.5)
    box(-1.5, 1.8, -6.8, 10, 3.2)
    box(8, 20.2, 22, 37, 9.0)
    # south range with its tiled lantern roof
    box(-7.2, 8, 14.3, 37, 8.7)
    box(-6.3, 1.8, 10, 14.3, 8.7)
    box(-8.8, -7.2, 26.5, 37, 8.7)
    box(-8.8, -7.2, 19.5, 26.5, 3.7)
    box(-1.2, 8, 18.2, 32.7, 11.2, 1.2, 'gabled')
    # corner tower
    box(15, 21, 31, 37.2, 10.8, 0.7, 'pyramidal')
    # high tiled wing and the flat blocks on either side of it
    box(-39, -6.3, 10, 18, 11.8, 1.1, 'gabled')
    box(-38.6, -20.3, 18, 34, 10.2)
    box(-38.6, -28.6, -0.4, 10, 6.6)
    box(-28.6, -15, 3, 10, 6.6)
    o = [(-14, -28.1), (20.2, -28.1), (20.2, -13), (21, -13), (21, -6.8), (20.2, -6.8), (20.2, 31), (21, 31), (21, 37.2), (-8.8, 37.2),
         (-8.8, 18), (-20.3, 18), (-20.3, 34), (-38.6, 34), (-38.6, 18), (-39, 18), (-39, 10), (-38.6, 10), (-38.6, -0.4), (-28.6, -0.4),
         (-28.6, 3), (-15, 3), (-15, 10), (-1.5, 10), (-1.5, -6.8), (-31.5, -6.8), (-31.5, -13), (-17.3, -13), (-17.3, -18.5), (-14, -18.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 290, 'g': [
        '......###..',
        '.....#####.',
        '.....#.#.#.',
        '.....#.#.#.',
        '###########',
        '###########',
        '#.#.#######',
        '#####.#.#.#',
        '#####.#.#.#']}
