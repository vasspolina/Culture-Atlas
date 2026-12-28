"""Setagaya Art Museum, in Kinuta Park.

A spread of low wings, most under one shallow vaulted roof each, joined by passages round a planted court. The entrance hall
stands on the east of the front court with its arched end to the park; a tiled-roof passage on slanting posts crosses to the
vaulted galleries; and at the west corner stands a quarter-round pavilion whose curved outer wall is high and whose roof falls
to the point of the quarter, over a deep canopy that follows the curve. A flat-roofed annexe lies to the west on a covered way.
Plan: the PLATEAU city model (Setagaya, 2025), which names the building, with the roofs read off the aerial of the Geospatial
Information Authority; the two agree to about 1 m. Measured (PLATEAU): highest point 13.5 m, most of the building 10.2 m, the
passage about 4 to 6 m, the annexe 4.6 to 4.9 m, the covered way 3.4 m. Off photographs: the hall 9.6 m to the eaves and 11.6 m to
the crown, the west gallery about 10 m. Estimated: that the plant tower and the pavilion's wall are the two that reach 13.5
and 13 m, the eaves of the other vaults, the flat roofs to the east. Seen: the front court from several sides, the pavilion
from the north-west; the north and east sides only from above. Left out: the sunken garden and its cascade, the front wall.
`along` runs east-north-east (bearing 77) from the point the city model was read from, `out` runs south-south-east.
"""


def draw(h):
    s = h.site(77, 35.6315, 139.6215)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The vaulted wings: north galleries, west gallery, the middle one, the east wing, the entrance hall.
    add(-6.9, 53.7, -45.8, -29.4, 0, 10.2, 2.4, 'round')
    add(19, 34, -40, -31, 0, 12)
    add(18.5, 35.1, -29.4, 6, 0, 10.2, 2.4, 'round')
    add(35.1, 53.3, -29.4, -10.8, 0, 9, 1.8, 'round')
    add(62, 78.4, -39.2, 6.5, 0, 10.2, 2.4, 'round')
    add(51.2, 67, 6.5, 42.9, 0, 11.6, 2, 'round')
    # Between them on the north: a flat link and the plant tower.
    add(53.5, 62, -38, -16.3, 0, 7.6)
    add(55.5, 70, -32, -24.5, 0, 13.5)
    # Flat roofs east of the hall, one with a rounded corner.
    p.append(h.part(s.ring([(67, 6.5), (84.8, 6.5), (84.6, 12), (82.6, 17), (79, 21), (74.5, 22.6), (74.5, 29.8), (67, 29.8)]), 0, 5.5))
    add(67, 74.5, 29.8, 45, 0, 4.5)
    add(70, 84.8, 33.5, 48.8, 0, 5.5)
    # The passage: glazed, under a pitched roof carried on posts along the front court.
    add(35.1, 51.2, 5.6, 8, 0, 3.6)
    add(23.6, 35.1, 6, 8, 0, 3.6)
    for k in range(7):
        add(24.4 + 4.2 * k, 25 + 4.2 * k, 9.4, 10, 0, 3.6)
    add(23.6, 51.2, 4.8, 10.6, 3.6, 5.2, 1.6, 'gabled')
    # The open frame along the hall's court side.
    add(47.4, 51.2, 13.5, 40.3, 3.1, 3.6)
    for k in range(6):
        add(47.6, 48.2, 14 + 5.1 * k, 14.6 + 5.1 * k, 0, 3.1)
    # The link to the pavilion, its roof with a rounded back.
    p.append(h.part(s.ring([(18.5, 1), (15.3, 1.7), (12.6, 2.7), (11.1, 3.9), (9.7, 5.6), (8.6, 8.5), (17, 8.5), (17, 16.2), (23.6, 16.5), (23.6, 6), (18.5, 6)]), 0, 4.6))
    # The quarter-round pavilion: bands that rise from the point to the curved wall; its canopy.
    c = (17, 8.5)
    n = 7
    for i in range(n):
        r0, r1 = 15 * i / n, 15 * (i + 1) / n
        z = 5 + 8 * ((i + .6) / n) ** 1.25
        p.append(h.part(s.arc(*c, r0, r1, 90, 180, 14) if i else s.ring([c, (c[0], c[1] + r1), (c[0] - r1 * .7, c[1] + r1 * .7), (c[0] - r1, c[1])]), 0, round(z if i < n - 1 else 13, 1)))
    p.append(h.part(s.arc(*c, 15, 17, 90, 180, 14), 2.8, 3.4))
    # The annexe and the covered way to it.
    add(-49.2, -26.8, -45.5, -30.7, 0, 4.7)
    add(-41.7, -27, -30.7, -15.5, 0, 4.7)
    add(-27, 14.8, -30, -25.5, 2.9, 3.4)
    for k in range(9):
        add(-26 + 4.9 * k, -25.6 + 4.9 * k, -26.2, -25.8, 0, 2.9)
    add(14.8, 18.5, -30, -2, 0, 3.4)
    o = [(-49.2, -45.5), (-26.8, -45.4), (-26.9, -30.4), (-6.9, -29.9), (-6.9, -45.8), (53.7, -45.8), (53.6, -38), (62, -38), (62, -39.2), (78.4, -39.2), (78.4, 1.5), (84.8, 1.7),
         (84.8, 48.8), (70, 48.8), (70, 45), (67, 45), (67, 42.9), (51.2, 42.9), (51.2, 40.3), (47.4, 40.3), (47.4, 13.5), (51.2, 13.5), (51.2, 10.6), (23.6, 10.6), (23.6, 16.5), (17, 16.2),
         (17, 25.5), (13.3, 25.2), (11, 24.6), (8.9, 23.8), (6.7, 22.4), (5, 20.9), (3.3, 18.7), (1.2, 15.5), (.4, 13.6), (0, 8.5), (8.6, 8.5), (11.1, 3.9), (15.3, 1.7), (14.8, -25.5),
         (-27, -25.5), (-27, -15.5), (-41.7, -15.5), (-41.7, -30.7), (-49.2, -30.7)]
    # From the park: the pavilion falling from its high edge, the passage, the hall's arched end.
    mark = ['#..........',
            '##.....###.',
            '###...#####',
            '####..#####',
            '####..#####',
            '###########',
            '###########',
            '####.#.####',
            '####.#.####']
    return {'o': [s.ring(o)], 'p': p, 'v': 330, 'g': mark}
