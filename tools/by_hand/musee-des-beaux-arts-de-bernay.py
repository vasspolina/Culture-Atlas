"""Musee des Beaux-Arts de Bernay: the old abbot's house of the abbey, a three-storey block in a chequer of brick and stone
under a steep slate roof between gable walls, with stone dormers along both fronts and a lower brick pavilion at each end.

Sources: photographs (pop.culture.gouv.fr, the town side; routes-touristiques.com and notesdemusees.blogspot.com, the garden
side; cdt27.media.tourinsoft.eu, the entrance); OpenStreetMap for the outline; IGN aerial photograph and LiDAR HD. Measured:
the outline, 10.4 m at the eaves and 15.9 m at the ridge, pavilions 8 m at the eaves and 9.9 m at the ridge (the lidar has a
gap on the garden slope, drawn like the other). Estimated: the size of the dormers and the places of the smaller ones.
Three brick chimneys are left out.

Frame: `along` runs east, `out` runs south to the garden, in metres from 49.088944, 0.598806 (a point in the garden,
about 24 m south of the house).
"""


def draw(h):
    s = h.site(90, 49.088944, 0.598806)
    P = h.part
    r = s.ring

    p = [
        P(r([(-10.4, -28.2), (12.2, -28.3), (12.2, -19.3), (-10.4, -18.7)]), 0, 15.9, 5.5, 'gabled'),
        # end pavilions, hipped away from the house
        P(r([(-17.0, -28.0), (-10.4, -28.0), (-10.4, -18.7), (-17.0, -18.6)]), 0, 9.9, 1.9, 'hipped'),
        P(r([(12.2, -28.2), (16.8, -28.3), (16.8, -19.5), (12.2, -19.4)]), 0, 9.9, 1.9, 'hipped'),
    ]
    # dormers, flush with both fronts
    for a, w, t in ((-6.2, 1.2, 12.9), (-2.8, .65, 12.1), (.6, 1.2, 12.9), (4.0, .65, 12.1), (7.3, 1.2, 12.9)):
        south = -18.95 - .0265 * (a + 10.4)
        p.append(P(s.box(a - w, a + w, -28.3, -25.2), 10.0, t, .7 * w, 'gabled'))
        p.append(P(s.box(a - w, a + w, south - 3.0, south + .2), 10.0, t, .7 * w, 'gabled'))
    return {
        'o': [r([(-17.0, -28.0), (-10.4, -28.2), (12.2, -28.3), (16.8, -28.3), (16.8, -19.5), (-17.0, -18.6)])],
        'p': p,
        'v': 180,
        'g': [
            '..#######..',
            '.#########.',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
        ],
    }
