"""East Slovak Gallery (Vychodoslovenska galeria), Hlavna 27, Kosice: the old county hall (Zupny dom).

A two-storey palace on the main street with a taller middle under a pediment, a tiled roof behind it, and two ranges
that run back round a long court to a block on the street behind. From two photographs of the front (slovakia.travel;
TASR, teraz.sk) and the view from above (Esri World Imagery).

Measured: the outline and the court (OpenStreetMap, relation 395603). Scaled from the square-on photograph of the front,
taking its mapped 27 m: cornice of the sides 11.5 m, cornice of the middle 14.5, point of the pediment 18, the middle
12.5 m wide. The main roof's ridges are placed from above; their height, and all heights of the ranges and the block
behind, are estimates. The south range lies in its neighbour's shadow from above and is drawn low, a guess.

`along` runs south with Hlavna and `out` west, toward the street and the cathedral, from the pin.
"""


def draw(h):
    s = h.site(160.9)
    part = h.part
    b = s.box
    c = -2.6                      # the middle of the front
    p = []
    # The front: two-storey sides under a hipped roof, the pedimented middle standing a little forward and higher.
    p.append(part(b(-15.8, 10.7, -8, 14), 0, 16, 4.5, 'hipped'))
    p.append(part(b(c - 6.2, c + 6.2, 6, 14.8), 0, 14.5))
    p.append(part(b(c - 6.5, c + 6.5, -6, 15.1), 14.5, 18, 3.5, 'gabled'))
    # The pilasters of the middle, the porch and its balcony.
    for a in (-5.6, -2.2, 2.2, 5.6):
        p.append(part(b(c + a - .45, c + a + .45, 14.8, 15.2), 5.2, 13.4))
    for a in (-2.6, 2.6):
        p.append(part(b(c + a - .7, c + a + .7, 14.8, 16), 0, 4.6))
    p.append(part(b(c - 3.4, c + 3.4, 14.8, 16.3), 4.6, 5.6))
    # Behind the front: the roofs of the stair and the hall reach into the court on both sides.
    p.append(part(b(-16.2, -6.2, -18.2, -8), 0, 15, 4, 'gabled'))
    p.append(part(b(-6.2, 1.4, -10.5, -8), 0, 11.5))
    p.append(part(b(1.4, 10.7, -18.1, -8), 0, 11, 3, 'hipped'))
    # The long north range, the low south one, and the block on the street behind.
    p.append(part(b(-16.8, -9.4, -65.7, -18.2), 0, 12, 3.2, 'gabled'))
    p.append(part(b(4.2, 10.7, -65.6, -18.1), 0, 5))
    p.append(part(b(-17, 10.7, -81.4, -65.7), 0, 14, 4.5, 'hipped'))
    o = s.ring([(10.7, 15), (-15.5, 13.2), (-16.2, -13), (-17, -81.7), (10.7, -81.1)])
    court = s.ring([(-9.4, -65.7), (4.2, -65.6), (4.2, -18.1), (1.4, -18.1), (1.3, -10.5), (-6.1, -10.5), (-6, -18.2), (-9.4, -18.2)])
    # The front from the street: the pediment over the tall middle, the lower sides, the gateway.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '#.##...##.#',
            '####...####']
    return {'o': [o, court], 'p': p, 'v': 71, 'g': mark}
