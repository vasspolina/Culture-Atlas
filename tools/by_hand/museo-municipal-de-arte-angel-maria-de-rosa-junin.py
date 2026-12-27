"""Museo Municipal de Arte Angel Maria de Rosa (MUMA), Junin: the former municipal market, two tiled wings meeting at a corner.

The market building became the museum's home in 1978. A photograph of about 1927 shows it as it stands today: two storeys, a cut
corner with a bay window, and in the middle of each wing a portal under a tall curved gable.
OpenStreetMap does not map the building. It was found by its address (Roque Saenz Pena 141, on the corner of Hipolito
Yrigoyen) between the house numbers mapped there, and matched to the aerial picture by its plan and its tiled roofs.
Measured on Esri's aerial picture, good to about 2 m: the wings (45 m on Saenz Pena, 43 m on Yrigoyen, 8 m deep), the iron-roofed
market hall behind them (22 by 29 m) with its slot of roof light. Read from photographs, scaled by people in them: eaves
7.3 m, portal gables 10.6 m, portal arch 4.7 m. Estimated: the ridge at 9.2 m, the hall's height, the flat roofs at the back.
Shops use part of the ground floor.

`along` runs south-east along Saenz Pena, from the corner; `out` runs south-west to that street.
"""


def draw(h):
    s = h.site(153.2, -34.5905, -60.9463)
    p = []
    F, N = 12.5, -23.0                        # the two street fronts

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    def roof(ring, base, top, rise, shape, fall=None):
        p.append([[ring], base, top, rise, shape, fall, 0])

    side, front = 243.2, 153.2
    # The market hall, its roof light, and the flat roofs behind it.
    roof(s.box(-15, 15, -17, 4.5), 0, 9.0, 2.2, 'gabled', side)
    roof(s.box(-9.5, 10, -7.6, -4.9), 8.6, 9.9, 0.5, 'gabled', side)
    flat(s.box(15, 22, -17, 4.5), 5.5)
    # The wings under tiles.
    roof(s.ring([(N, 4.5), (N, F - 4), (N + 4, F), (22, F), (22, 4.5)]), 0, 9.2, 1.9, 'gabled', side)
    roof(s.ring([(N, -31), (N, F - 4), (N + 4, F), (-15, F), (-15, -31)]), 0, 9.2, 1.9, 'gabled', front)

    steps = ((3.3, 7.9), (2.7, 8.6), (2.1, 9.3), (1.5, 10.0), (0.9, 10.6))

    def portal(place, turn):
        """The curved gable in steps, and the carved case round the arch. place(across, forward) -> ring of a box."""
        base = 0
        for half, top in steps:
            flat(place(-half, half, -0.5, 0.35), top, base)
            base = top
        for x in (-2.0, 1.3):
            flat(place(x, x + 0.7, 0.35, 0.8), 5.2)
        flat(place(-2.0, 2.0, 0.35, 0.8), 6.0, 4.7)
        flat(place(-1.0, 1.0, 0.35, 0.7), 8.6, 6.0)

    portal(lambda x0, x1, d0, d1: s.box(2.5 + x0, 2.5 + x1, F + d0, F + d1), side)
    portal(lambda x0, x1, d0, d1: s.box(N - d1, N - d0, -6.5 + x0, -6.5 + x1), front)
    # The roofs that run back from the portals to the hall.
    roof(s.box(-0.3, 5.3, 4.5, F - 0.4), 7.3, 9.4, 2.1, 'gabled', front)
    roof(s.box(N + 0.4, -15, -9.3, -3.7), 7.3, 9.4, 2.1, 'gabled', side)
    # Small stepped gables that close the two far ends.
    for half, top in ((2.4, 8.3), (1.5, 9.0), (0.7, 9.6)):
        flat(s.box(19.2 - half, 19.2 + half, F - 0.4, F + 0.3), top, 7.0)
        flat(s.box(N - 0.3, N + 0.4, -28.2 - half, -28.2 + half), top, 7.0)
    # The cut corner: bay window with its own tiled roof, and the gable over it.
    r = 2 ** -0.5

    def corner(w0, w1, d0, d1):
        c = (N + 2, F - 2)
        return s.ring([(c[0] + (w - d) * r, c[1] + (w + d) * r) for w, d in ((w0, d0), (w1, d0), (w1, d1), (w0, d1))])

    flat(corner(-2.1, 2.1, -0.2, 0.7), 7.0, 3.6)
    roof(corner(-2.5, 2.5, -0.2, 1.1), 7.0, 7.9, 0.9, 'skillion', 288.2)
    for half, top in ((2.8, 8.6), (2.1, 9.3), (1.4, 9.9), (0.7, 10.4)):
        flat(corner(-half, half, -0.7, -0.1), top, 7.3)
    ground = s.ring([(N, -31), (N, F - 4), (N + 4, F), (22, F), (22, -17), (-15, -17), (-15, -31)])
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '#.#######.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the crossing, straight at the cut corner.
    return {'o': [ground], 'p': p, 'v': 108, 'g': mark}
