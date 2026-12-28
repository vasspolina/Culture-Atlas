"""Musee des Beaux-Arts de Pau, rue Mathieu-Lalanne: a white, severe block between classicism and Art Deco, designed by
Jacques Ruillier in 1929-1931 (Wikipedia, OpenStreetMap).

A front block of five bays between grooved pilasters, three of them open as a porch over a wide flight of steps; one deep
cornice all round; behind it top-lit rooms under a set of low hipped tile roofs.

Sources: photographs of the entrance front (cityzeum.com) and of the side towards the library (tourist office); IGN
aerial. Measured: the outline from OpenStreetMap; heights from IGN's open lidar survey (LiDAR HD): cornice about 12.3 m,
ridges 13.6 to 15.3 above the street. Estimated from the photographs: the floor 1.7 m up, the porch openings, the steps'
depth and the cornice's overhang. Left out: the glass link and the library beside it, banners and sculptures.

Frame: h.site(143) at 43.29768, -0.36448: `along` runs with the front, south-east; `out` runs to the street, south-west.
"""


def draw(h):
    s = h.site(143, 43.29768, -.36448)
    P, x = h.part, s.box
    body = [(10.7, 7.2), (10.7, 2.5), (17, 2.5), (17, -3.7), (17.9, -3.7), (17.9, -16.6), (17, -16.6), (17, -22.5), (10.3, -22.5),
            (10.3, -24.1), (-10.3, -24.1), (-10.3, -22.8), (-17.1, -22.8), (-17.1, -16.8), (-18.3, -16.8), (-18.3, -3.8),
            (-16.9, -3.8), (-16.9, 2.5), (-10.3, 2.5), (-10.3, 7.2)]
    back = [(10.7, 3.6)] + body[1:-1] + [(-10.3, 3.6)]
    eaves = [(11.5, 8), (11.5, 3.3), (17.8, 3.3), (17.8, -3), (18.7, -3), (18.7, -17.3), (17.8, -17.3), (17.8, -23.3),
             (11.1, -23.3), (11.1, -24.9), (-11.1, -24.9), (-11.1, -23.6), (-17.9, -23.6), (-17.9, -17.5), (-19.1, -17.5),
             (-19.1, -3.1), (-17.7, -3.1), (-17.7, 3.3), (-11.1, 3.3), (-11.1, 8)]
    f = 1.7
    p = [
        P(s.ring(back), 0, 11.5),
        # front wall over and beside the three openings
        P(x(-10.3, 10.7, 3.6, 7.2), 0, f),
        P(x(-10.3, 10.7, 3.6, 7.2), 6.6, 11.5),
        P(x(-10.3, -4.95, 3.6, 7.2), f, 6.6),
        P(x(-2.05, -1.25, 3.6, 7.2), f, 6.6),
        P(x(1.65, 2.45, 3.6, 7.2), f, 6.6),
        P(x(5.35, 10.7, 3.6, 7.2), f, 6.6),
        P(s.ring(eaves), 11.5, 12.3),
        # roofs: front block and its two shoulders, the three top-lit rooms, the range behind
        P(x(-10.7, 11.1, -4.4, 7.6), 12.3, 15.1, 2.8, 'hipped'),
        P(x(11.1, 17.4, -4.4, 2.9), 12.3, 13.9, 1.6, 'hipped'),
        P(x(-17.3, -10.7, -4.4, 2.9), 12.3, 13.9, 1.6, 'hipped'),
        P(x(-6.2, 6.4, -17.2, -4.4), 12.3, 15.3, 2.7, 'hipped'),
        P(x(6.4, 18.2, -17.2, -4.4), 12.3, 14.4, 2.1, 'hipped'),
        P(x(-18.6, -6.2, -17.2, -4.4), 12.3, 14.4, 2.1, 'hipped'),
        P(x(-17.4, 17.4, -24.2, -17.2), 12.3, 13.7, 1.4, 'hipped'),
        # blocks beside the steps
        P(x(-10.6, -8, 7.2, 10.4), 0, 1.6),
        P(x(8.4, 11, 7.2, 10.4), 0, 1.6),
    ]
    p += [P(x(-8, 8.4, 7.2, 11.2 - .7 * k), .34 * k, .34 * (k + 1)) for k in range(5)]
    p += [P(x(a - .4, a + .4, 7.2, 7.6), 0 if abs(a) > 9 else f, 11.5) for a in (-9.9, -5.35, -1.65, 2.05, 5.75, 10.3)]
    return {'o': [s.ring(body[:1] + [(11, 10.4), (-10.6, 10.4)] + body[-1:0:-1])], 'p': p, 'v': 45, 'g': [
        '.....#.....',
        '...#####...',
        '##.#.#.#.##',
        '...........',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##']}
