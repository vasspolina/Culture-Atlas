"""Musee de Louviers, place Ernest Thorel: the front range of the town hall group, two brick and stone wings either side of
a taller stone pavilion with a bulging slate roof and a small lantern. The two ends of the front carry pediments; the word
MUSEE stands on the western one.

Sources: photographs (cirkwi.com, the square and the courtyard side; ville-louviers.fr; guide-tourisme-france.com);
OpenStreetMap for the outline; IGN aerial photograph and LiDAR HD. Measured: the outline; wings about 10 m at the eaves, 13.3 m
(west) and 13.8 m (east) at the ridge; pavilion about 12 m at the eaves and 17.7 m at the top of its roof. Estimated: the
lantern, which the lidar misses (its top, about 22 m, is read off a photograph). The long wing that runs south from the
east corner along the street is the town hall and is left out; that the museum has the whole front range is inferred.

Frame: `along` runs east along the front on the square, `out` runs south to the courtyard, in metres from
49.21455, 1.16865.
"""


def draw(h):
    s = h.site(90, 49.21455, 1.16865)
    P = h.part
    b = s.box

    def across(q):
        q[6] = 1
        return q

    p = [
        # west wing, hipped at its free end
        P(b(-24.1, -12, -14.2, -4.7), 0, 13.3, 3.3, 'hipped'),
        P(b(-19.3, -7, -14.2, -4.7), 0, 13.3, 3.3, 'gabled'),
        # east wing, up to the corner with the town hall
        P(s.ring([(4.9, -14.3), (22.4, -14.3), (25.8, -4.6), (4.9, -4.8)]), 0, 10.2),
        P(b(4.9, 20.5, -14.3, -4.8), 10.2, 13.8, 3.6, 'gabled'),
        P(b(13.0, 23.6, -14.3, -4.8), 10.2, 13.8, 3.6, 'hipped'),
        # end bays with their pediments
        across(P(b(-24.1, -17.3, -14.7, -10.5), 0, 11.4, 1.4, 'gabled')),
        across(P(b(15.4, 22.3, -14.8, -10.5), 0, 12.2, 1.7, 'gabled')),
        # pavilion
        P(b(-7, 4.8, -16.4, -4.4), 0, 12.2),
        across(P(b(-4.2, 2.0, -17.0, -13.4), 0, 13.8, 1.5, 'gabled')),
        across(P(b(-3.6, 1.4, -8.0, -4.1), 0, 13.6, 1.4, 'gabled')),
    ]
    # its bulging roof, in steps
    for z0, z1, d in ((12.2, 13.0, .35), (13.0, 13.8, .6), (13.8, 14.6, .95), (14.6, 15.3, 1.35), (15.3, 15.9, 1.8),
                      (15.9, 16.5, 2.3), (16.5, 17.1, 2.8), (17.1, 17.7, 3.4)):
        p.append(P(b(-7 + d, 4.8 - d, -16.4 + d, -4.4 - d), z0, z1))
    # lantern
    p += [
        P(s.circle(-1.1, -10.2, 1.3, 8), 17.7, 19.3),
        P(s.circle(-1.1, -10.2, 0.85, 8), 19.3, 20.8),
        P(s.circle(-1.1, -10.2, 1.1, 8), 20.8, 22.2, 1.4, 'dome'),
    ]
    return {
        'o': [s.ring([(-24.1, -14.2), (-7, -14.2), (-7, -16.4), (4.8, -16.4), (4.8, -14.3), (22.4, -14.3), (25.8, -4.6),
                      (4.8, -4.8), (4.8, -4.4), (-7, -4.4), (-7, -4.7), (-24.1, -4.7)])],
        'p': p,
        'v': 180,
        'g': [
            '.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
