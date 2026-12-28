"""Musee des Beaux-Arts de Chambery, place du Palais de Justice: the town's old corn hall, raised and turned into a museum
and library that opened in 1889; reopened after renovation in 2012.

A long narrow stone block, arcaded below, with a steep slate roof behind a cornice and a taller roof over the three middle
bays; narrow pavilions close the two ends.

Sources: photographs of the front (Chambery tourist office) and Panoramax street view of the front and north end; web
summaries for the dates; OpenStreetMap's outline (from the cadastre); IGN's aerial photograph and LiDAR HD heights.
Measured, to about half a metre: the outline, the cornice at 15.4 m, the slates' break at 19.2 m, the ridge at 21.4 m, the
middle roof at 21.0 m rising to 23.1 m. The back was seen from the air only. The balustrade's statues are left out.

Frame: h.site(126.4) at the pin, which stands on the square: `along` runs south-east from the square into the building,
`out` south-west along the front, in metres.
"""


def draw(h):
    s = h.site(126.4)
    P = h.part
    p = [
        P(s.box(7.1, 20.6, -22.7, 36.4), 0, 15.4),
        # the pavilions step forward a little
        P(s.box(6.6, 21.1, -22.9, -15.1), 0, 15.6),
        P(s.box(6.6, 21.0, -0.8, 14.5), 0, 15.6),
        P(s.box(6.6, 21.0, 28.8, 36.7), 0, 15.6),
        # slate roof: steep below, low above
        P(s.box(8.0, 20.0, -21.9, 35.2), 15.4, 19.2),
        P(s.box(8.0, 20.0, -21.9, 35.2), 19.2, 21.4, 2.2, 'hipped'),
        P(s.box(7.8, 20.2, -0.4, 13.2), 15.6, 21.0),
        P(s.box(7.8, 20.2, -0.4, 13.2), 21.0, 23.1, 2.1, 'pyramidal'),
    ]
    return {
        'o': [s.ring([(6.8, -22.8), (6.8, -15.1), (7.1, -15.1), (7.0, -0.8), (6.7, -0.8), (6.7, 14.6), (6.9, 14.6), (6.9, 28.8),
                      (6.7, 28.8), (6.7, 36.6), (20.9, 36.6), (21.0, 28.8), (20.5, 28.8), (20.5, 14.2), (20.9, 14.2),
                      (20.9, -0.5), (20.6, -0.5), (20.6, -15.1), (21.1, -15.1), (21.1, -22.7)])],
        'p': p,
        'v': 126,
        'g': [
            '....###....',
            '....###....',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
