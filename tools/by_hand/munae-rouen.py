"""Munae, Musee national de l'Education, 185 rue Eau-de-Robec, Rouen: the late medieval timber-framed house called the
Maison des Quatre Fils Aymon, on the corner of rue Eau-de-Robec and rue du Ruissel. Its storeys step out over the street,
its tall slate gable looks west over rue du Ruissel, two dormers look north, and a taller plain house joins it on the east.

Sources: photographs (waymarking.com, the corner, both street fronts; munae.fr, the corner); OpenStreetMap, whose outline
carries the museum's name; IGN aerial photograph and LiDAR HD. Measured: the outline, corner house about 12 m at the north
eaves and 16.4 m at the ridge, south range 12.3 and 17 m, flat roof behind it about 14 m, east house 15 and 17.5 m, yard
building 3.8 m. Estimated: the two storey heights (4 and 7.6 m) and the depth of the overhangs (from photographs), and the
size of the dormers.

Frame: h.site(81.5, 49.4414, 1.10164): `along` runs east up rue Eau-de-Robec, `out` runs south down rue du Ruissel, in metres.
"""


def draw(h):
    s = h.site(81.5, 49.4414, 1.10164)
    P = h.part
    b = s.box

    def across(q):
        q[6] = 1
        return q

    p = [
        # corner house, each storey a little further out than the one below
        P(b(-2.7, 6.2, -0.8, 6.0), 0, 4.0),
        P(b(-3.2, 6.2, -1.3, 6.4), 4.0, 7.6),
        P(b(-3.7, 6.2, -1.8, 6.8), 7.6, 16.6, 4.6, 'gabled'),
        # its two dormers on the north
        P(b(-1.6, 0.2, -1.6, 1.2), 11.5, 14.6, 1.3, 'gabled'),
        P(b(2.4, 4.2, -1.6, 1.2), 11.5, 14.6, 1.3, 'gabled'),
        # range running south along rue du Ruissel
        P(b(-2.7, 6.2, 6.0, 15.0), 0, 4.0),
        P(b(-3.2, 6.2, 6.4, 15.0), 4.0, 7.6),
        P(b(-3.7, 6.2, 6.8, 15.0), 7.6, 12.2),
        P(b(1.8, 6.2, 5.0, 15.0), 12.2, 14.0),
        P(b(-3.7, 4.2, 4.0, 15.0), 12.2, 16.9, 4.7, 'gabled'),
        P(b(-3.5, -0.6, 8.2, 10.0), 11.8, 14.4, 1.0, 'gabled'),
        # taller house on the east
        across(P(b(6.2, 12.3, -1.3, 7.8), 0, 17.5, 2.6, 'gabled')),
        P(b(6.2, 11.0, 7.8, 9.4), 0, 13.4),
        # low building in the yard
        P(b(6.2, 11.8, 9.4, 14.9), 0, 3.8),
    ]
    return {
        'o': [s.ring([(-3.4, -1.5), (12.4, -1.3), (12.0, 6.9), (11.8, 14.9), (-3.4, 15.0)])],
        'p': p,
        'v': 135,
        'g': [
            '......#....',
            '.....###...',
            '..#.#####..',
            '.########..',
            '###########',
            '#.##.#.#.##',
            '###########',
            '#.##.#.#.#.',
            '##########.',
            '.#.#.###.#.',
            '.#########.',
        ],
    }
