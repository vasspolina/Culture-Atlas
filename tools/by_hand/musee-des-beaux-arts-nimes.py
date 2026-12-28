"""Musee des Beaux-Arts de Nimes, rue Cite-Foulc: by Max Raphel, who won the competition of 1902; opened in 1907 and
renovated by Jean-Michel Wilmotte in 1987.

A free-standing stone block with a projecting bay in the middle of each side, the tall portal with its attic on the
street, and over the middle a raised hall with a glass ridge that lights the atrium.

Sources: photographs of the street front (apidae-tourisme.com, generationvoyage.fr), encyclopaedia entries for the
dates; OpenStreetMap's outline (from the cadastre); IGN's aerial photograph and LiDAR HD heights. Measured, to about
half a metre: the outline, the eaves at 12.8 m, the raised hall at 17.5 m, its ridge at 19.7 m, the attic at 15.8 m.
Estimated: the attic's depth and the front steps. The other three sides were seen from the air only.

Frame: h.site(72) at the pin: `along` runs east-north-east towards rue Cite-Foulc, `out` south-south-east, in metres.
"""


def draw(h):
    s = h.site(72)
    P = h.part
    p = [
        P(s.box(-13.6, 13.1, -24.4, 15.0), 0, 15.8, 3.0, 'hipped'),
        # the bays in the middle of the sides, their ridges running in to the raised hall
        P(s.box(-7.3, 6.5, -26.6, -11.0), 0, 14.7, 1.5, 'gabled'),
        P(s.box(-7.1, 6.9, 1.0, 17.0), 0, 14.9, 1.7, 'gabled'),
        P(s.box(-15.5, -3.6, -9.8, 0.6), 0, 14.6, 1.0, 'gabled'),
        P(s.box(2.6, 15.4, -10.8, 0.7), 0, 14.6, 1.0, 'gabled'),
        # portal attic
        P(s.box(13.9, 15.5, -10.8, 0.7), 0, 15.8),
        # raised hall
        P(s.box(-7.3, 6.9, -18.2, 9.2), 0, 19.8, 2.3, 'hipped'),
        # steps
        P(s.box(15.4, 17.0, -7.4, -2.7), 0, 0.5),
        P(s.box(15.4, 16.3, -7.0, -3.1), 0, 1.0),
    ]
    return {
        'o': [s.ring([(-13.6, -24.4), (-7.3, -24.4), (-7.3, -26.6), (6.5, -26.6), (6.5, -24.6), (13.0, -24.6), (13.1, -10.8), (15.4, -10.8),
                      (15.4, 0.7), (13.2, 0.8), (13.2, 14.3), (6.9, 14.5), (6.9, 17.0), (-7.0, 17.0), (-7.0, 15.0), (-13.3, 15.0), (-13.6, 0.6),
                      (-15.5, 0.5), (-15.5, -9.8), (-13.6, -9.8)])],
        'p': p,
        'v': 240,
        'g': [
            '...#####...',
            '..#######..',
            '...#####...',
            '###########',
            '#.#.###.#.#',
            '###.....###',
            '###.###.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
        ],
    }
