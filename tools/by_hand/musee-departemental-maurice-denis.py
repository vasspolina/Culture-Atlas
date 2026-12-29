"""Musee departemental Maurice Denis ("Le Prieure"), Saint-Germain-en-Laye: the former royal hospital where the painter
lived. A long two-storey range faces the terraced garden; the chapel wing with a steep tiled roof crosses its north-west
end, a small square belfry stands where they meet, and a taller block with a hipped roof closes the other end.

Sources: photographs (en.francevelotourisme.com, the garden front twice, the path along it, the chapel);
OpenStreetMap for the outline; IGN aerial photograph and LiDAR HD. Measured: the outline; chapel wing 11 m at the eaves and
17 m at the ridge, long range 11.2 and 15.2 m, tall block 15 and 20 m, its south-east lean-to 15.5 falling to 11 m, porch on
the court 2.7 m. Estimated: the belfry's height (about 19 m) and width, read off the garden photographs. The court side is
drawn from the aerial and the lidar only; three small dormers there are left out. The metal-roofed building by the gate, which
OpenStreetMap calls the chapel, is left out: the chapel photographed is the wing of the house.

Frame: h.site(149, 48.8927, 2.0872): `along` runs south-east down the garden front, `out` runs south-west into the
garden, in metres.
"""


def draw(h):
    s = h.site(149, 48.8927, 2.0872)
    P = h.part
    b = s.box

    lean = P(b(32.3, 39.0, -5.1, 4.2), 11.2, 15.5, 4.3, 'skillion')
    lean[5] = 149
    p = [
        # chapel wing
        P(b(-15.4, -5.5, -14.5, 4.1), 0, 17.0, 5.9, 'hipped'),
        # long range
        P(b(-10.5, 21.5, -5.6, 3.9), 0, 15.2, 4.0, 'gabled'),
        # belfry
        P(b(-8.1, -5.9, -1.8, 0.4), 13.0, 17.8),
        P(b(-8.3, -5.7, -2.0, 0.6), 17.8, 19.0, 1.2, 'pyramidal'),
        # tall block and the lower strip before it
        P(b(20.8, 32.3, -9.0, 7.8), 0, 20.0, 5.0, 'hipped'),
        P(b(18.2, 20.8, -9.0, -5.5), 0, 10.8),
        P(b(18.0, 20.8, 3.8, 7.8), 0, 12.6),
        # south-east end
        P(b(32.3, 39.0, -5.1, 7.9), 0, 11.3),
        lean,
        # porch on the court
        P(s.ring([(24.2, -9.0), (24.3, -11.8), (26.9, -11.9), (28.2, -10.9), (28.4, -9.0)]), 0, 2.8),
    ]
    return {
        'o': [s.ring([(-5.5, 3.9), (18.0, 4.1), (18.0, 7.8), (39.0, 7.9), (39.0, -5.1), (32.3, -5.1), (32.3, -9.0),
                      (28.4, -9.0), (28.2, -10.9), (26.9, -11.9), (24.3, -11.8), (24.2, -9.0), (18.2, -9.0), (18.1, -5.5),
                      (-5.5, -5.6), (-5.5, -14.5), (-15.4, -14.5), (-15.4, 4.1), (-5.5, 4.1)])],
        'p': p,
        'v': 59,
        'g': [
            '...#.......',
            '...#....##.',
            '.#.#...####',
            '#########.#',
            '###########',
            '####.#.##.#',
            '#.#########',
            '#.##.#.##.#',
            '#.##.#.####',
        ],
    }
