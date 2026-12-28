"""Musee Bossuet, 5 place Charles de Gaulle, Meaux: the former bishops' palace, north of the cathedral, between its court and
the Bossuet garden. Its low halls and two-storey chapel are of the 12th century; it was remodelled in the 17th.

Two steep-roofed ranges stand back to back. The north one looks on the garden over an arcade; the south one, on the court, ends
in the chapel's round apse, and a tall square pavilion rises from its middle. Two narrow wings run on to the west.

Sources: photographs of the garden front, the court front, the west wing and the whole from the air (musee-bossuet.fr,
paris1972-versailles2003.com, france-voyage.com, filmfrance.net, leparisien.fr); pop.culture.gouv.fr and
inventaire.iledefrance.fr for the dates; OpenStreetMap for the outline; IGN's aerial photograph and its older surface model
(no LiDAR HD published here yet), read to about 1 m: ridges of both ranges 18.7 m, pavilion 24.6 m, wings 13 m, cross range
16 m, garden eaves 10.3 m. Estimated: the eaves on the court side and the apse roof, which that model blurs. The Maison du Brie and
the small buildings on the street are not drawn.

Frame: h.site(358.5, 48.9607, 2.8785): `along` runs north, from the court to the garden, `out` runs east, in metres.
"""
import math


def draw(h):
    s = h.site(358.5, 48.9607, 2.8785)
    P = h.part
    b = s.box
    apse = [(0.9 + 3.8 * math.cos(math.radians(t)), 20.0 + 4.0 * math.sin(math.radians(t))) for t in range(0, 181, 15)]
    p = [
        # garden range
        P(b(5.1, 17.8, -20.8, 21.5), 0, 18.7, 8.4, 'gabled'),
        # court range: west part, chapel with its apse
        P(b(-4.8, 5.1, -21.5, -8.4), 0, 18.7, 6.7, 'gabled'),
        P(b(-5.1, 5.1, -0.4, 19.9), 0, 18.6, 8.0, 'gabled'),
        P(s.circle(0.9, 20.0, 3.9, 24), 0, 14.4, 3.8, 'cone'),
        # pavilion on the court
        P(b(-9.5, 5.1, -8.4, -0.4), 0, 24.6, 4.0, 'hipped'),
        # cross range and the two west wings
        P(b(-4.4, 12.9, -24.0, -19.5), 0, 16.0, 3.4, 'gabled'),
        P(b(-4.3, -0.1, -37.2, -23.5), 0, 13.0, 3.4, 'gabled'),
        P(b(12.9, 17.6, -37.8, -20.8), 0, 13.0, 3.4, 'gabled'),
    ]
    return {
        'o': [s.ring([(17.6, -37.8), (17.8, 21.5), (5.1, 20.6)] + apse + [(-5.1, 19.9), (-5.1, -0.4), (-9.5, -0.4), (-9.5, -8.4),
                      (-4.8, -8.4), (-4.3, -37.2), (-0.1, -37.2), (-0.1, -24.0), (12.9, -24.0), (12.9, -37.8)])],
        'p': p,
        'v': 200,
        'g': [
            '.....##....',
            '.....##....',
            '.########..',
            '#########..',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
