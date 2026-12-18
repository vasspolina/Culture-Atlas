"""Museo del Prado, Madrid (Juan de Villanueva, 1785 to 1819; rear galleries 1914 to 1956; extension Rafael Moneo, 2007).

OpenStreetMap outlines the Villanueva building well (about 211 m long, the portico on the Paseo del Prado, the apse
behind), but its 47 parts are overlapping floor areas with heights counted in storeys of 3.2 m, 3 to 16 m, so the
building stood as a patchwork with no portico. Here the outline is kept and the volumes are drawn anew on it, from
photographs (Wikimedia Commons: the general view from the west over the Paseo, the Velazquez portico head-on, the
north end with the Goya entrance) and the plan on Wikipedia: two end pavilions about 45 m square, two galleries
between them, and the central body with its six-column Doric portico under a stepped attic and the hall and apse
behind. Behind, up the slope, Moneo's brick block around the cloister of the Jeronimos, placed from OpenStreetMap's
outline of it ('Claustro de Los Jeronimos'), with the low roof-garden link between.

No heights are published in what was read; all are estimated from the photographs by counting against people and the
columns: portico columns 10.5 m, gallery cornice 15 m, end pavilions 18.5 m, attic over the portico 20 m, hall roof
22 m, Moneo's block 20 m (OpenStreetMap gives the church beside it 20 m). Plan positions are the mapped ones. The
sloping ground (the north end stands a storey higher) is not drawn.

`along` runs north-north-west with the facade, from the Murillo entrance (south, about -99) to the Goya entrance
(north, about 112); `out` runs east, away from the Paseo: the portico front is at out = -41, the apse at out = 14,
the cloister block from out = 68 to 112.
"""


def draw(h):
    s = h.site(350.6)
    part = h.part
    p = []

    # The galleries either side of the centre: the Villanueva range on the Paseo, and the later ranges behind it.
    for a0, a1 in ((-54, -8.4), (12, 58.3)):
        p.append(part(s.box(a0, a1, -32, -15), 0, 17, 2, 'hipped'))
    p.append(part(s.box(-55.3, -15, -15, 17.8), 0, 12))
    p.append(part(s.box(19.2, 60.5, -15, 17.5), 0, 12))

    # The end pavilions: Murillo to the south, the rotunda pavilion to the north, a storey taller than the galleries.
    p.append(part(s.box(-98.8, -54, -43.5, 1.7), 0, 21, 2.5, 'hipped'))
    p.append(part(s.box(58.3, 103.2, -43.5, 1.1), 0, 21, 2.5, 'hipped'))
    # The Goya entrance on the north end: the Ionic porch between two stair blocks.
    p.append(part(s.box(103.2, 108.8, -34.2, -7.5), 0, 15))
    p.append(part(s.box(103.2, 112.4, -40.3, -34.2), 0, 5))
    p.append(part(s.box(103.2, 112.4, -7.5, -2.1), 0, 5))

    # The central body: the block between the galleries, the hall's roof above it, and the apse behind.
    p.append(part(s.box(-15, 19.2, -32, 9), 0, 15))
    p.append(part(s.box(-9, 13, -30, 7), 15, 22, 3, 'hipped'))
    apse = [(-12.3, 6.9), (-7.6, 6.9), (-6.1, 10.0), (-4.6, 11.6), (-0.8, 13.8), (1.4, 14.2), (5.4, 13.7), (8.0, 12.2),
            (10.4, 9.6), (11.5, 6.9), (16.8, 6.9)]
    p.append(part(s.ring(apse), 0, 16))

    # The Velazquez portico: six Doric columns, the entablature on them, and the stepped attic with the relief.
    p.append(part(s.box(-8.4, 12, -35, -32), 0, 14.5))
    for i in range(6):
        a = -7.4 + i * 3.68
        p.append(part(s.box(a - 0.8, a + 0.8, -41.4, -39.8), 0, 10.5))
    p.append(part(s.box(-8.4, 12, -41.4, -35), 10.5, 14.5))
    p.append(part(s.box(-6.5, 10.1, -40.6, -32), 14.5, 17.5))
    p.append(part(s.box(-3.7, 7.3, -40.2, -32), 17.5, 20))

    # Moneo's extension: the brick block around the Jeronimos cloister, its lantern, and the roof garden that joins
    # it to the back of the old building.
    cube = s.ring([(12.6, 69.5), (50.3, 74.1), (44.4, 111.7), (6.5, 106.0)])
    link = s.box(14, 50, 17.5, 71)
    p.append(part(cube, 0, 20))
    p.append(part(s.ring([(23.2, 84.8), (48.0, 88.6), (44.4, 111.7), (19.7, 107.9)]), 20, 22))
    p.append(part(link, 0, 4))

    # Its mark: the long front with the portico's columns and the attic over them.
    mark = ['....###....',
            '...#####...',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the Paseo del Prado, looking east at the Velazquez portico.
    return {'o': h.mapped['o'] + [cube, link], 'p': p, 'v': 81, 'g': mark}
