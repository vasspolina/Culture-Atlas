"""Musee Jean de La Fontaine, 12 rue Jean de La Fontaine, Chateau-Thierry: the house where the poet was born, a Renaissance
town house of 1559 (culture.gouv.fr), reopened in January 2026 after restoration.

A tall three-storey stone block under a hipped tile roof stands back between a court and a garden; a lower wing runs from it
to the street along the north side of the court, and a double flight of steps climbs to the door.

Sources: photographs of the court and garden sides (tourism and press pages); OpenStreetMap's outline (the cadastre); IGN's
aerial photograph and LiDAR HD. Measured, to about half a metre: the plan, main eaves 12.4 m, ridge 17.4 m, wing eaves 8.4 m
and ridge 10.3 m. Estimated from the photographs: the steps. The house next door to the north, whose roof was new in the
aerial, is left out: no source found says that it belongs to the museum. Chimneys, dormer and railings are left out.

Frame: h.site(19) at 49.04675, 3.399994: `along` runs north-north-east, `out` towards the court and the street, in metres.
"""


def draw(h):
    s = h.site(19, 49.04675, 3.399994)
    P, b = h.part, s.box
    p = [P(b(-8.6, 10.6, -4.6, 4.5), 0, 12.0),
         P(b(-8.9, 10.9, -4.9, 4.8), 12.0, 12.4),                      # cornice
         P(b(-8.7, 10.7, -4.7, 4.6), 12.4, 17.4, 5, 'hipped'),
         P(b(6.1, 10.6, 4.5, 15.1), 0, 10.3, 1.9, 'gabled'),            # wing to the street
         P(b(-1, 1.8, 4.5, 6.3), 0, 1.5)]                               # landing at the door
    for i in range(4):                                                  # the two flights
        t = 1.2 - .3 * i
        P0 = .8 * i
        p += [P(b(-1.8 - P0, -1 - P0, 4.9 + .25 * i, 6.5 + .25 * i), 0, t),
              P(b(1.8 + P0, 2.6 + P0, 4.9 + .25 * i, 6.5 + .25 * i), 0, t)]
    o = [(-8.6, -4.6), (10.6, -4.6), (10.6, 15.1), (6.1, 15.1), (6.1, 4.5), (1.8, 4.5), (1.8, 6.3), (-1, 6.3), (-1, 4.5), (-8.6, 4.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 300, 'g': [
        '.######....',
        '########...',
        '########...',
        '#.#.#.##...',
        '##########.',
        '#.#.#.#####',
        '########.##',
        '#.#.#.##.##',
        '###.#######',
        '##...######']}
