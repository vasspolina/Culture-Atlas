"""Wolverhampton Art Gallery, Lichfield Street: a two-storey stone front with a rounded corner to St Peter's Gardens, a pillared
porch under a small pediment, glazed gallery roofs round a square behind it, and later wings at the back with a triangular roof.

Measured: every roof level, from the Environment Agency's open 1 m laser survey (first return), moved 2 m west to fit
OpenStreetMap's outline (way 85581636), which gives the plan; the outline agrees with the Esri aerial. Heights are above the
Lichfield Street pavement (156.9 m above sea level); the gardens on the west lie about 1 m higher, and the drawing is level.
Estimated from photographs: the porch (width, depth, columns), the pediment's width and the curve of the corner.
Seen: the street front, the corner and the garden side in photographs, and the roofs from the air. The back was seen only from
the air.
Left out: balustrades, carved panels, chimneys, plant, the terrace wall, and the building that adjoins on the east.

`along` runs along Lichfield Street from the gardens (bearing 67), `out` runs towards the street, metres from h.site's point.
"""


def draw(h):
    s = h.site(67, 52.5868, -2.12704)
    part, box, ring = h.part, s.box, s.ring

    def deep(r, base, top, roof, shape='hipped'):           # a roof whose ridge runs back from the street
        return [[r], base, top, roof, shape, 67, 0]
    p = [
        part(ring([(-9.7, 3.4), (15.9, 3.4), (15.6, 23.9), (-7.7, 24), (-9, 23.7), (-10.1, 22.8), (-10.8, 21.1)]), 0, 13.2),          # front building
        part(ring([(-9.7, 3.4), (-7.4, -36.4), (-7, -37.6), (-6.2, -38.4), (-5, -38.3), (.2, -34.6), (.2, 3.4)]), 0, 12.7),           # wing on the gardens
        part(ring([(.2, -34.6), (13.7, -25), (12.6, -23.2), (18.3, -19.8), (14, -1), (14, 3.4), (.2, 3.4)]), 0, 12.2),                # middle of the back
        part(ring([(18.3, -19.8), (19.7, -22.2), (27.6, -.8), (14, -.8)]), 0, 12.5),                                                  # triangular wing
        part(ring([(2.4, -1.2), (28.6, -.7), (28.2, 3.4), (2.4, 2.2)]), 0, 13.3),                                                     # long glazed roof
        deep(box(-9, -.2, 4.2, 22.4), 13.2, 15.2, 1.9),                                                                               # gallery roofs
        deep(box(9.8, 15.4, 4.2, 22.4), 13.2, 14.7, 1.4),
        part(box(-.2, 9.8, 4.2, 9), 13.2, 14.5, 1.2, 'gabled'),
        part(box(-.2, 9.8, 16.6, 21.4), 13.2, 14.4, 1.1, 'gabled'),
        part(box(1.4, 7.9, 10.8, 14.6), 13.2, 14.9),
        deep(box(-8.3, -.2, -34, 3.2), 12.7, 14.3, 1.5),
        [[box(-9.5, -7.4, -5.6, -.2)], 0, 15.7, 1.2, 'gabled', 157, 0],                                                                    # end pavilion on the gardens
        part(box(1, 7.2, 22.4, 24.6), 0, 13.6),                                                                                       # middle of the front
        deep(box(1, 7.2, 22.4, 24.6), 13.6, 15.7, 1.6, 'gabled'),
        part(box(.1, 8.1, 24, 26.2), 7.2, 8.5),                                                                                       # porch
        part(box(.1, 8.1, 24, 26.4), 0, 1.4),
        part(box(2.4, 5.8, 26.4, 27.6), 0, .7),
    ]
    p += [part(box(a - .35, a + .35, 25.3, 26), 1.4, 7.2) for a in (.7, 2, 6.2, 7.5)]
    outline = ring([(-10.8, 21.1), (-7.4, -36.4), (-7, -37.6), (-6.2, -38.4), (-5, -38.3), (13.7, -25), (12.6, -23.2), (18.3, -19.8), (19.7, -22.2), (27.6, -.8), (28.6, -.7),
                    (28.2, 3.4), (16, 3.4), (15.6, 23.9), (8.1, 24), (8.1, 26.4), (.1, 26.4), (.1, 24), (-7.7, 24), (-9, 23.7), (-10.1, 22.8)])
    # The stone front: blank carved panels above, windows below, the porch and pediment in the middle.
    mark = ['.....#.....',
            '....###....',
            '###########',
            '#...###...#',
            '#...#.#...#',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 10, 'g': mark}
