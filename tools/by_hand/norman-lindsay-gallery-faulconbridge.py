"""The Norman Lindsay Gallery: a sandstone cottage of the 1890s under one wide tiled roof, which Lindsay carried down over a colonnade.

The colonnade and its roof are the artist's own alteration (New South Wales heritage inventory; Wikipedia).
Plan measured: OpenStreetMap's outline, which the Esri aerial matches, gives the square roof (20 by 19 m) and the rooms at the
back; the ridge was traced on the aerial. No height is published: the photograph of the front, scaled from the door and the
20 m width, gives the floor 0.8 m, the eaves about 4.4 m and the ridge about 8.2 m. The four stone chimneys, 8.9 m, stand above
the ridge in every photograph; their places are from their shadows. Estimated: the setting back of the walls behind the columns,
the number of columns on the sides, and the rooms behind the house (3 to 5.2 m), seen in one photograph from the air.
Left out: the pergola on the north-east side, the statues, the fountain and the other buildings in the garden.
`along` runs north-east (bearing 52.8) from the middle of the house, `out` runs south-east to the front.
"""


def draw(h):
    s = h.site(52.8, -33.680629, 150.561525)

    def roof(a0, a1, o0, o1, base, top, rise, shape):
        return [[s.box(a0, a1, o0, o1)], base, top, rise, shape, None, 0]
    p = [
        h.part(s.box(-9.7, 9.7, -9.4, 9), 0, 0.8),                    # the floor of the colonnade
        h.part(s.box(-7.2, 7.4, -9.4, 6.4), 0.8, 4),                  # the house
        roof(-10, 10, -9.4, 9.3, 4, 8.2, 3.8, 'hipped'),
        # The rooms behind it, round a small court.
        roof(-13.4, -8, -18, -12.3, 0, 5.2, 2, 'pyramidal'),
        roof(-3, 6.4, -18, -12, 0, 5.2, 2, 'hipped'),
        h.part(s.box(6.4, 9.8, -16.3, -12), 0, 3.4),
        roof(6.4, 9.8, -12, -9.4, 0, 4.4, 1, 'gabled'),
        h.part(s.box(-12.7, 1, -12.3, -9.4), 0, 3.2),
        h.part(s.box(-13.2, -2.3, -21.7, -18), 0, 3),
    ]
    for a, o in ((-3.2, -3.2), (-3.2, 1.9), (8, -3.2), (8, 1.8)):
        p.append(h.part(s.box(a - 0.5, a + 0.5, o - 0.4, o + 0.4), 4.4, 8.9))
    column = lambda a, o: p.append(h.part(s.circle(a, o, 0.22, 8), 0.8, 4))
    for i in range(12):
        column(-9.4 + 18.8 * i / 11, 8.7)
    for i in range(1, 9):
        column(-9.4, 8.7 - 1.95 * i)
        column(9.4, 8.7 - 1.95 * i)
    o = [(-10, 9.3), (10, 9.3), (10, -9.4), (9.8, -9.4), (9.8, -16.3), (6.4, -16.3), (6.4, -18), (-2.3, -18), (-2.3, -21.7),
         (-13.2, -21.7), (-13.2, -18), (-13.4, -18), (-13.4, -12.3), (-12.7, -12.3), (-12.7, -9.4), (-10, -9.4)]
    # The roof with its chimneys, and the colonnade.
    mark = ['..#.....#..',
            '..#.....#..',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 345, 'g': mark}
