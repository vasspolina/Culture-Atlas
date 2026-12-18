"""North Korea Peace Museum, Panmunjom: the hall put up for the signing of the Korean Armistice Agreement on
27 July 1953 (no architect recorded), with the smaller hall of the armistice talks (1951 to 1953) 20 m south of it.

The signing hall is one storey: white walls with a dark timber frame under a broad corrugated roof, hipped with a
small gable at the top of the west end, where a white dove is painted over the entrance, and a porch on two posts
below it. A wing of the same height stands against the north side, and its ridge runs on across the hall to a
second small gable, also with a dove, over the south slope: the roof is a T. The talks hall is a small house under
a low hipped roof, with a gabled porch on its west end.

Sources: OpenStreetMap, which maps both buildings by name (the signing hall is way 195877888, "Armistice Signing
Museum"; the talks hall way 195877890) and the stone at the entrance with its inscription; Esri World Imagery,
where the outlines fit the roofs and the roof's ridges and hips can be read; and Wikimedia Commons photographs: the
entrance end with the dove and the stone ("2016-10-16 North Korea Peace Museum", "Demilitarized Zone of Korea 12"),
the hall from a corner, along one long side ("Building where the Korean Armistice Agreement was signed"), the whole
roof from the south across the fields in 1976 ("North Korean Peace Museum (1976) - Panmunjom"), and the talks hall
from its entrance end ("Armistice Talks Hall (4630597291)", "Hall of Armistice Talks"). Wikipedia (North Korea
Peace Museum) gives the history and no dimensions. The north wing was seen only from above.

Nothing here is published. The plan is OpenStreetMap's: the hall 37.3 by 20.4 m, the wing 19.2 by 14.9 m, the
porch 6.8 m wide, the talks hall 13.4 by 7 m. Every height is an estimate from the photographs, by the doors and
the people in them: the hall's walls 4 m, its ridge about 8.6 m; the talks hall's walls 3 m, its ridge about 4.9 m.
The roofs are drawn 1.2 m and 0.7 m wider than the walls, for the eaves.

The record's pin lies on a shelter in the yard about 35 m north-west of the hall; OpenStreetMap carries the
museum's name on that shelter as well. The frame is at the hall's south-east corner. `along` runs west-north-west
(292 degrees) with the hall's long south wall, towards the entrance end; `out` runs north-north-east, across the
hall and into the wing, so the talks hall has a negative `out`.
"""


def draw(h):
    s = h.site(292, 37.9608623, 126.6646143)
    part = h.part
    p = []

    WALL, EAVE, RIDGE = 4.0, 3.7, 8.6
    L, D = 37.3, 20.4                 # the signing hall
    W0, W1, WN = 10.2, 29.4, 35.3     # the wing: from, to (along), and its north wall (out)
    MID = (W0 + W1) / 2               # the cross ridge
    E = 1.2                           # eaves

    # The signing hall and its wing: walls.
    p.append(part(s.box(0, L, 0, D), 0, WALL))
    p.append(part(s.box(W0, W1, D - 0.5, WN), 0, WALL))

    # The hall's roof: one ridge along the hall, hipped ends with a small gable at the top.
    p.append(part(s.box(-E, L + E, -E, D + E), EAVE, RIDGE, RIDGE - EAVE, 'half-hipped'))
    # The wing's roof, hipped at the north, running into the hall's north slope.
    p.append(part(s.box(W0 - E, W1 + E, 9.0, WN + E), EAVE, RIDGE - 0.1, RIDGE - 0.1 - EAVE, 'hipped'))
    # The cross ridge, from the wing over the hall's ridge to the small gable with the dove above the south slope.
    p.append(part(s.box(MID - 4, MID + 4, 6.3, 22.0), 6.9, RIDGE, RIDGE - 6.9, 'gabled'))

    # The entrance porch on the west end: two posts and a low roof below the hall's eaves.
    for o in (7.6, 13.2):
        p.append(part(s.box(L + 2.2, L + 2.55, o - 0.17, o + 0.18), 0, 3.0))
    p.append(part(s.box(L, L + 3.3, 6.2, 14.6), 3.0, 3.7, 0.5, 'hipped'))

    # The hall of the armistice talks: OpenStreetMap's four corners, in this frame.
    T = [(25.4, -21.6), (12.0, -22.6), (12.6, -29.6), (26.0, -28.5)]
    ax, ay = 0.997, 0.078             # its long axis, towards its entrance end
    cx, cy = 25.7, -25.05             # the middle of that end

    def on(d, w):
        """A point d metres out from the entrance end along the axis, w metres to the side."""
        return (cx + d * ax - w * ay, cy + d * ay + w * ax)

    p.append(part(s.ring(T), 0, 3.0))
    p.append(part(s.ring([on(0.7, 4.2), on(-14.1, 4.2), on(-14.1, -4.2), on(0.7, -4.2)]), 2.8, 4.9, 2.1, 'hipped'))
    # Its porch: a small gable on two posts, the ridge in line with the hall.
    p.append(part(s.ring([on(1.7, 1.7), on(-2.4, 1.7), on(-2.4, -1.7), on(1.7, -1.7)]), 2.6, 3.9, 1.3, 'gabled'))
    for w in (-1.4, 1.4):
        p.append(part(s.ring([on(1.5, w - 0.12), on(1.25, w - 0.12), on(1.25, w + 0.12), on(1.5, w + 0.12)]), 0, 2.6))

    o = [
        s.ring([(0, 0), (L, 0), (L, 7.0), (L + 2.4, 7.0), (L + 2.4, 13.8), (L, 13.8), (L, D), (W1, D), (W1, WN),
                (W0, WN), (W0, D), (0, D)]),
        s.ring(T),
    ]
    g = [
        '.....#.....',
        '....###....',
        '...##.##...',
        '..#######..',
        '.#########.',
        '###########',
        '.#.##.##.#.',
        '.#.#...#.#.',
        '.###...###.',
    ]
    return {'o': o, 'p': p, 'v': 112, 'g': g}
