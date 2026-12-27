"""National Gallery (Hor Silp Chao Fa), Chao Fa Road, Bangkok: the former Royal Mint (Carlo Allegri, opened 1902).

Architect and dates from Wikipedia ("National Gallery (Thailand)"). Drawn from photographs: the front on Chao Fa Road
(Commons, "National Gallery of Thailand, February 2024.jpg"), the tall pavilion and the steel water tower from the court
(Flickr 'hb01', see sources), and Esri World Imagery from above at several dates. Footprint: OpenStreetMap relation
20710624, which fits the aerial picture. A two-storey pavilion with a hipped roof and a pedimented front stands in the
middle of the street side; one-storey halls under long tiled roofs run round a court.
No height is published. Estimated from the photographs: pavilion eaves 9 m, ridge 13 m; halls 4.8 m to the eaves, 7.8 m
to the ridge; water tower 12 m. The two plain halls inside the court are seen only from above: their 4.5 m is a guess.
Along runs northeast (bearing 48.3), away from Chao Fa Road; out runs southeast.
"""


def draw(h):
    s = h.site(48.3, 13.7592, 100.4940)
    P = h.part
    p = [
        # halls round the court
        P(s.box(-36.8, 45.8, -34.6, -17.6), 0, 7.8, 3.0, 'gabled'),
        P(s.box(-36.8, 45.8, 33.0, 48.7), 0, 7.8, 3.0, 'gabled'),
        P(s.box(-20.6, 30, 24.8, 33.0), 0, 5.0),
        P(s.box(29.5, 45.8, -34.6, 48.7), 0, 7.8, 3.0, 'gabled'),
        P(s.box(-36.8, -21.3, -34.9, -1.5), 0, 7.6, 2.8, 'hipped'),
        P(s.box(-37.6, -20.6, 17.0, 48.7), 0, 7.6, 2.8, 'hipped'),
        P(s.box(-24.1, 1.6, -40.2, -34.6), 0, 3.6),
        # halls inside the court
        P(s.box(-4.5, 14.5, -17.6, -1.2), 0, 4.5),
        P(s.box(14.5, 28.5, -17.0, 24.5), 0, 4.5),
        # the pavilion, its canopy to the court, and the pedimented front
        P(s.box(-41.0, -19.8, -2.3, 17.3), 0, 13.0, 4.0, 'hipped'),
        P(s.box(-19.8, -17.6, -2.3, 17.3), 3.9, 4.3),
        P(s.box(-45.2, -30.0, 2.0, 13.4), 0, 12.6, 3.7, 'gabled'),      # its ridge runs back from the pediment
    ]
    # water tower in the court: four legs, a tank in two tiers
    a, o = -3.0, 5.6
    for da in (-1, 1):
        for do in (-1, 1):
            p.append(P(s.box(a + da * 3.0 - .35, a + da * 3.0 + .35, o + do * 2.6 - .35, o + do * 2.6 + .35), 0, 9.0))
    p.append(P(s.box(a - 3.6, a + 3.6, o - 3.0, o + 3.0), 9.0, 10.6))
    p.append(P(s.box(a - 2.6, a + 3.6, o - 3.0, o + 3.0), 10.6, 12.0))
    o_ = s.ring([(45.7, -34.4), (1.6, -34.4), (1.6, -40.2), (-24.1, -40.2), (-24.1, -34.9), (-36.8, -34.9), (-36.8, -2.3),
                 (-41, -2.3), (-41, 2), (-45.2, 2), (-45.2, 13.4), (-41.6, 13.4), (-41.6, 17.3), (-37.8, 17.3), (-37.8, 48.7), (45.8, 48.7)])
    inner = s.ring([(-4.5, -17.6), (-21, -17.6), (-20.6, 24.8), (14.3, 24.8), (14.3, -1.2), (-4.5, -1.2)])
    return {'o': [o_, inner], 'p': p, 'v': 52, 'g': [
        '.....#.....',
        '....#.#....',
        '...#...#...',
        '..#######..',
        '..#.#.#.#..',
        '..#######..',
        '###.....###',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########']}
