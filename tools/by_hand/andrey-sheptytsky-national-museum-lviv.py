"""Andrey Sheptytsky National Museum in Lviv, Prospekt Svobody 20: the former city museum of industry.

1898-1904, Jozef Kajetan Janowski and others (lia.lvivcenter.org). A freestanding block round an inner court and a
top-lit stair hall, its front to the avenue crowned by a four-sided dome between two small domed bays. From the
photographs on that page (front, both front corners, the back) and the view from above (Esri World Imagery).

Measured: the outline and the court (OpenStreetMap, relation 254623); the ridges and the roof over the hall, from
above. Scaled from the photographs of the front, taking its mapped 34.5 m: cornice 17 m, balustrade 18.4, small domes
about 22.5, the platform on the main dome about 27. That last is allowed for the dome's standing back and may be a
metre or two out. How high the tin roofs rise behind the balustrade is an estimate.

`along` runs south with the avenue and `out` west, toward it, from the pin.
"""


def draw(h):
    s = h.site(166.4)
    part = h.part
    b = s.box
    c = -8                        # the middle of the front
    p = []
    # The walls, to the cornice, round the court.
    south, north, west, east = 9.9, -24.6, 25.1, -33.9
    p.append(part(b(north, south, -16.2, west), 0, 17))
    p.append(part(b(north, south, east, -23.2), 0, 17))
    p.append(part(b(north, -13.8, -23.2, -16.2), 0, 17))
    p.append(part(b(.2, south, -23.2, -16.2), 0, 17))
    # The balustrade.
    for q in ((north, south, west - .5, west), (north, south, east, east + .5), (north, north + .5, east, west), (south - .5, south, east, west)):
        p.append(part(b(*q), 17, 18.4))
    # The tin roofs behind it, and the flat glazed one over the stair hall.
    p.append(part(b(north + 1.4, -11.8, -32.5, 23), 17, 20, 2.8, 'gabled'))
    p.append(part(b(-1, south - 1.4, -32.5, 23), 17, 20, 2.8, 'gabled'))
    p.append(part(b(north + 1.4, south - 1.4, -32.5, -23.2), 17, 20, 2.8, 'hipped'))
    p.append(part(b(-13, .2, -16.2, -10), 17, 20, 2.8, 'gabled'))
    p.append(part(b(-11.8, -1, -10, 10), 17, 18.2))
    p.append(part(b(north + 1.4, south - 1.4, 11, 24), 17, 20, 2.8, 'hipped'))
    # The middle of the front, between two bays with paired columns, each under a small dome.
    p.append(part(b(c - 5, c + 5, 24, 26.4), 0, 18.4))
    for a in (c - 7.3, c + 7.3):
        p.append(part(b(a - 2.3, a + 2.3, 23.5, 28.2), 0, 7.4))
        p.append(part(b(a - 1.9, a + 1.9, 23.5, 26.6), 7.4, 15))
        for d in (-1.6, 1.6):
            p.append(part(s.circle(a + d, 27.5, .45, 10), 7.4, 15))
        p.append(part(b(a - 2.3, a + 2.3, 23.5, 28.2), 15, 18.6))
        p.append(part(b(a - 1.9, a + 1.9, 24, 27.8), 18.6, 20.2))
        p.append(part(b(a - 1.7, a + 1.7, 24.2, 27.6), 20.2, 22.5, 2.2, 'dome'))
    # The porch.
    p.append(part(b(c - 2.6, c + 2.6, 26.4, 28), 0, 6.4))
    p.append(part(b(c - 2.9, c + 2.9, 26.2, 28.3), 6.4, 7.8, 1.3, 'gabled'))
    # The main dome: four curved sides up to a platform with a railing, and the carved attic before it.
    m = 17.5
    for z0, z1, w in ((17, 19.6, 6.6), (19.6, 21.2, 6.3), (21.2, 22.6, 5.7), (22.6, 23.8, 4.9), (23.8, 24.8, 4), (24.8, 25.6, 3), (25.6, 26.2, 2.4), (26.2, 27, 2.8)):
        p.append(part(b(c - w, c + w, m - w, m + w), z0, z1))
    p.append(part(b(c - 1.8, c + 1.8, 23.4, 24.8), 18.4, 22.2))
    p.append(part(s.circle(c, m, .15, 8), 27, 31))
    o = s.ring([(north, west), (north, east), (south, east), (south, 24.8), (1.6, 24.8), (1.6, 28.3), (-17.5, 28.3), (-17.5, west)])
    # The front: the dome with its platform between the two small ones, over the columns and the porch.
    mark = ['....###....',
            '.....#.....',
            '....###....',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '#####.#####']
    return {'o': [o, b(-13.8, .2, -23.2, -16.2)], 'p': p, 'v': 70, 'g': mark}
