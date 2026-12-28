"""Shoji Ueda Museum of Photography, Hoki: four concrete blocks in a row on one base, with a long curved wall behind.

By Shin Takamatsu, 1995 (museum pages, Hidden Japan). The gaps between the blocks frame Mount Daisen to the east. The
plan is OpenStreetMap's outline together with the national aerial photograph, which also shows the curved wall running
on past the outline at both ends. No height is published: 12 m for the blocks, 3 m for the base, 6 m for the lobby
roof and 8.5 m for the north end of the curved wall are estimated from three photographs of the north and east sides
and from the shadows in the aerial. The low rear wing (3.5 m) is known only from its shadow. The walls around the
forecourt are left out.
`along` runs east-south-east (103.3 degrees) towards the mountain; `out` runs along the row, to the south.
"""


def draw(h):
    s = h.site(103.3, 35.389861, 133.435833)
    a0, a1, top = -9.8, 4, 12
    curve = [(3, -60), (-1, -53.5), (-5, -47.5), (-9, -41), (-13, -33), (-16, -23), (-17.5, -15), (-18, -5), (-18, 5),
             (-17, 15), (-15, 25), (-12, 33), (-8, 40), (-3.5, 46)]
    p = [
        h.part(s.box(a0, a1, -31, 29.5), 0, 3),                   # the base
        h.part(s.box(a0, a1, -31, -18), 3, top),                  # the large north block
        h.part(s.box(a0, a1, 11, 17.5), 3, top),
        h.part(s.box(a0, a1, 21.5, 29.5), 3, top),
        # The second block: a hollow half, and a half open to the north in three floors.
        h.part(s.box(a0, a1, -2.3, 5.2), 3, 9.5),
        h.part(s.box(a0, a1, -2.3, -1.1), 9.5, top),
        h.part(s.box(a0, a1, 4, 5.2), 9.5, top),
        h.part(s.box(a0, a0 + 1.2, -1.1, 4), 9.5, top),
        h.part(s.box(a1 - 1.2, a1, -1.1, 4), 9.5, top),
        h.part(s.box(a0, a1 - .8, -3, -2.3), 3, top),
        h.part(s.box(a0, a0 + 1, -6.7, -3), 3, top),
        h.part(s.box(a1 - 1, a1, -6.7, -3), 3, top),
        h.part(s.box(a0 + 1, a1 - 1, -6.7, -3), 5.8, 6.4),
        h.part(s.box(a0 + 1, a1 - 1, -6.7, -3), 8.6, 9.2),
        h.part(s.box(a0 + 1, a1 - 1, -6.7, -3), 11, top),
        # The lobby between the row and the curved wall, and its canopy over the entrance.
        h.part(s.ring([(a0, -31), (a0, 33)] + curve[11:3:-1]), 0, 5.8),
        h.part(s.ring([(-13, -33), (-10.8, -37), (-6, -35.5), (-6, -31), (a0, -31)]), 5.2, 5.8),
        # The low wing behind the curved wall.
        h.part(s.ring([(-24.9, -41)] + curve[3:10] + [(-23.6, 16.4)]), 0, 3.5),
    ]
    # The curved wall, high at its north end.
    hs = [8.5, 7.8, 7.2, 6.7, 6.3, 6.1, 6, 6, 6, 6, 5.6, 5, 4.4]
    for (a, b), (c, d), z in zip(curve, curve[1:], hs):
        n = ((c - a) ** 2 + (d - b) ** 2) ** .5
        x, y = -(d - b) / n * .8, (c - a) / n * .8
        p.append(h.part(s.ring([(a, b), (c, d), (c + x, d + y), (a + x, b + y)]), 0, z))
    # The steps up to the entrance.
    for i in range(6):
        p.append(h.part(s.ring([(-8.6 - .67 * i, -41 + 1.35 * i), (3.5 - 1.5 * i, -41 + 1.35 * i), (3.5 - 1.5 * i, -31), (-13, -31)]), .5 * i, .5 * i + .5))
    o = s.ring([(-24.9, -41)] + curve[3::-1] + [(4, -59.4), (-4, -47), (4, -41), (4, 29.5), (a0, 29.5), (a0, 36), (-3.5, 46)] + curve[12:8:-1] + [(-23.6, 16.4)])
    mark = ['.......####',
            '.##.##.####',
            '.##.##.####',
            '.##.##.####',
            '.##.##.####',
            '###########']
    return {'o': [o], 'p': p, 'v': 260, 'g': mark}
