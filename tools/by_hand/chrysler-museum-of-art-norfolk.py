"""Chrysler Museum of Art, 1 Memorial Place, Norfolk, Virginia (Peebles & Ferguson, 1933, as the Norfolk Museum of Arts
and Sciences; wings of the 1960s and 1970s; Hartman-Cox, 1989, which enclosed the old courtyard as Huber Court;
renovation reopened 2014).

From the photograph across The Hague (Wikimedia Commons, "Chryslermuseum.jpg": the arcaded entrance front with its
cornice, the two square pavilions with red hipped roofs and small flat caps standing behind it, a pediment between
them) and Esri World Imagery at zoom 19 (every roof below traced from it: the skylit front block, the two pavilions,
the red-roofed hipped wing on the northeast, the skylit galleries northwest and south with red lean-tos along their
southwest sides, the flat blocks to the east). OpenStreetMap's footprint (way 407401697) agrees with the imagery
within a metre or two but leaves out the two lean-tos. No heights are published: all are estimates from the
photograph, scaled by the pavilions' width in the imagery (about 12 m): front cornice about 15 m, pavilions to about
20 m at the eaves and 23.5 m at the ridge, the galleries 10 to 14 m.
`along` runs down the entrance front from its northwest corner toward the southeast (bearing 145); `out` runs toward
The Hague (southwest); the entrance front is at out = 51.5, from along = -26 to 13.5.
"""


def draw(h):
    s = h.site(145, 36.856363, -76.29298)
    part = h.part
    p = []
    # The entrance front on The Hague: a flat-roofed block with a long raised skylight.
    p.append(part(s.box(-26, 13.5, 18, 51.5), 0, 15.0))
    p.append(part(s.box(-15, 1.5, 17.5, 42.5), 15.0, 17.0))
    # Between the pavilions, the gabled hall whose pediment shows over the cornice.
    p.append(part(s.box(-14.5, 1.0, 2, 19), 0, 18.5, 3.5, 'gabled'))
    # The two pavilions, square with red hipped roofs and a small flat cap.
    for a0 in (-28.5, 1.0):
        p.append(part(s.box(a0, a0 + 12.3, 7.3, 19.4), 0, 23.5, 3.5, 'pyramidal'))
        p.append(part(s.box(a0 + 4.6, a0 + 7.7, 11.8, 14.9), 23.0, 24.4))
    # Northwest galleries: skylit, with a red lean-to along the southwest side.
    p.append(part(s.box(-53, -31, 6, 35.5), 0, 10.0))
    p.append(part(s.box(-51, -45, 9, 25), 10.0, 12.0))
    p.append(part(s.box(-50, -29.5, 28.5, 34), 10.0, 12.0))
    p.append(part(s.box(-53, -28, 35.5, 39.5), 0, 6.0, 2.0, 'skillion'))
    # South galleries beside the front, the same way, and the skylit block behind them.
    p.append(part(s.box(14, 39, 27, 36), 0, 10.0))
    p.append(part(s.box(16.5, 37, 28.5, 34.5), 10.0, 12.0))
    p.append(part(s.box(13.5, 39, 36, 39), 0, 6.0, 2.0, 'skillion'))
    p.append(part(s.box(13.5, 42, 3, 27), 0, 12.0))
    p.append(part(s.box(33, 41, 8.5, 23), 12.0, 14.0))
    # The middle: Huber Court (the old courtyard, enclosed in 1989) and the blocks round it.
    p.append(part(s.box(-31, -1, -27, 1), 0, 14.0))
    p.append(part(s.box(-31, 1, 1, 7.5), 0, 12.0))
    p.append(part(s.box(-44, -28, -26, 6), 0, 12.0))
    p.append(part(s.box(-1, 31, -26, 3), 0, 9.0))
    p.append(part(s.box(-25.5, 13, -36, -26), 0, 10.0))
    # The northeast wing with its red hipped roof.
    p.append(part(s.box(-25.5, 13, -48.5, -36), 0, 16.0, 4.0, 'hipped'))
    # Low blocks at the north and east corners.
    p.append(part(s.box(-36, -25.5, -42, -28), 0, 9.0))
    p.append(part(s.box(13, 24.5, -48, -26), 0, 8.0))
    o = s.ring([(-26, 51.5), (13.5, 51.5), (13.5, 39), (39, 39), (39, 27), (42, 27), (42, 3), (31, 3), (31, -26),
                (24.5, -26), (24.5, -48), (13, -48), (13, -48.5), (-25.5, -48.5), (-25.5, -42), (-36, -42), (-36, -28),
                (-44, -28), (-44, 6), (-53, 6), (-53, 39.5), (-26, 39.5)])
    # The mark: the arcaded front with the two pavilions' hipped roofs above it.
    mark = [
        '...........',
        '.#.....#...',
        '###...###..',
        '###...###..',
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 55, 'g': mark}
