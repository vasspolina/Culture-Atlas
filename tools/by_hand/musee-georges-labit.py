"""Musee Georges-Labit, 17 rue du Japon, Toulouse: a small neo-Moorish villa by Jules Calbairac, built for the traveller
Georges Labit to hold what he brought back from the Far East, in a garden by the Canal du Midi. A low square house on a basement
storey, a taller entrance tower with a glazed blue-green dome in the middle of the front, and a wide stair up to its door.

Sources: photographs (lonelyplanet.fr, tourisme-occitanie.com, monumentum.fr, musees-occitanie.fr, routard.com: front,
corner, garden side); OpenStreetMap; IGN aerial photograph and LiDAR HD. Measured: the outline, roof 8.8 to 9.2 m, skylight 9.9 m, dome
top 13.8 m, stair landing 2.9 m. Estimated: tower cornice at 11.4 m, the stair's lower steps and balustrades, the garden balcony. The
spike on the dome, chimneys, tiles and coloured banding are left out.

Frame: h.site(110) at the pin: `along` runs with the front (east-south-east), `out` runs to the street (south-south-west),
in metres.
"""


def draw(h):
    s = h.site(110)
    P = h.part
    plan = s.ring([(-9.4, 7.2), (8.1, 7.2), (8.1, 3.0), (6.7, 3.0), (6.7, -3.7), (8.0, -3.7), (8.0, -8.6), (-9.5, -8.6),
                   (-9.4, -3.4), (-8.5, -3.4), (-8.5, 3.3), (-9.4, 3.3)])
    c = -0.8
    p = [
        P(plan, 0, 8.4),
        # eaves
        P(s.box(-9.9, 8.6, 6.9, 7.7), 8.2, 8.7),
        P(s.box(-9.9, 8.5, -9.1, -8.3), 8.2, 8.7),
        # the four roofs and the skylight between them
        P(s.box(-9.7, 8.3, -8.8, -3.5), 8.4, 9.2, 0.8, 'hipped'),
        P(s.box(-8.6, -4.2, -3.5, 2.6), 8.4, 9.3, 0.9, 'hipped'),
        P(s.box(1.0, 6.8, -3.5, 2.6), 8.4, 9.3, 0.9, 'hipped'),
        P(s.box(-9.6, -3.6, 2.6, 7.4), 8.4, 9.2, 0.8, 'hipped'),
        P(s.box(2.0, 8.3, 2.6, 7.4), 8.4, 9.2, 0.8, 'hipped'),
        P(s.box(-3.8, 0.7, -3.4, 1.8), 8.4, 9.9, 1.2, 'gabled'),
        # entrance tower and dome
        P(s.box(c - 2.5, c + 2.5, 2.3, 7.7), 0, 10.6),
        P(s.box(c - 2.9, c + 2.9, 1.9, 8.1), 10.6, 11.4),
        P(s.box(c - 2.4, c + 2.4, 2.4, 7.6), 11.4, 13.9, 2.5, 'dome'),
        # balcony on the garden side
        P(s.box(-2.4, 1.0, -9.6, -8.6), 2.9, 3.9),
        # stair
        P(s.box(c - 2.0, c + 2.0, 7.7, 9.4), 0, 2.4),
    ]
    for i in range(5):
        p.append(P(s.box(c - 2.0, c + 2.0, 9.4 + 1.05 * i, 10.45 + 1.05 * i), 0, 2.0 - 0.4 * i))
    for k in (-1, 1):
        e = c + k * 2.0
        lo, hi = min(e, e + k * 0.35), max(e, e + k * 0.35)
        for i, t in enumerate((3.3, 2.9, 2.3, 1.7)):
            p.append(P(s.box(lo, hi, 7.7 + 1.7 * i, 9.4 + 1.7 * i), 0, t))
    return {
        'o': [plan],
        'p': p,
        'v': 20,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '...##.##...',
            '####...####',
            '#.##...##.#',
            '#.##.#.##.#',
            '####.#.####',
            '#.#######.#',
            '#.#######.#',
        ],
    }
