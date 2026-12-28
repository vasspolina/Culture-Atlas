"""Palazzo Morando, Costume Moda Immagine, Via Sant'Andrea 6, Milan: a nobleman's house of the late 16th century, rebuilt in
the 18th, now the city's museum of costume and fashion.

A two-storey front with a deep cornice, a paved court behind it with a glass-walled passage over the arches of one side, and a
garden wing beyond.

Measured: the plan and heights from the Lombardy region's town map, which OpenStreetMap does not have: eaves 13.0 m on the
street, 9.4 m for the terraces on the court's far sides, 12.7 m for the west arm, 11.6 m for the garden wing, 3.8 m for its
terrace, 16.0 m for the round lantern. The ridges, and the glass passage, which the map does not show, are read off
the region's aerials of 2015 and 2021, which lean opposite ways. Photographs show the front and the court.
Estimated: the roofs' rise (about 22 degrees), the glass passage's level (floor about 5 m, top 9.4 m, to match the terrace beside it) and
the small raised rooms at the west corner, whose roofs are simplified. Which rooms behind the court are the museum's was not
established: all that shares the old tiled roof is drawn.
Left out: the modern block at no. 8, the house at no. 2 and the garden.

Frame: `along` runs north-east (50.5 degrees) up Via Sant'Andrea; `out` runs south-east, away from the street.
"""


def draw(h):
    b = 50.5
    s = h.site(b, 45.4685, 9.1964)

    def roof(pts, eaves, rise, way, shape='gabled'):
        return [[s.ring(pts)], eaves - 0.2, eaves + rise, rise, shape, (b + way) % 360, 0]
    ring = [(-2.5, 7.9), (-1.4, 6.7), (0.6, 6.7), (1.9, 7.9), (2.0, 10.0), (0.6, 11.3), (-1.2, 11.3), (-2.6, 9.9)]
    p = [
        h.part(s.ring([(-18.2, -18.9), (5.7, -18.9), (4.6, -5.0), (3.7, -5.1), (-6.7, -7.2), (-7.0, -6.5), (-13.8, -6.6), (-18.3, -7.5)]), 0, 13.0),   # street front
        roof([(-18.2, -19.9), (5.8, -19.9), (4.7, -5.6), (-18.3, -6.2)], 13.0, 2.6, 90),
        h.part(s.ring([(-18.5, -7.5), (-13.9, -6.6), (-14.4, 1.0), (-8.2, 1.9), (-9.1, 6.7), (-14.8, 6.4), (-14.4, 1.4), (-19.0, 1.4)]), 0, 12.7),       # west arm
        roof([(-18.5, -7.5), (-13.6, -6.6), (-14.1, 1.4), (-19.0, 1.4)], 12.7, 1.6, 0, 'skillion'),
        h.part(s.ring([(-19.1, 1.4), (-14.4, 1.4), (-15.2, 9.5), (-19.6, 9.5)]), 0, 15.0),                                                             # its raised rooms
        roof([(-19.1, 1.2), (-14.3, 1.2), (-15.1, 9.7), (-19.7, 9.7)], 15.0, 1.4, 90),
        h.part(s.ring([(-14.8, 6.3), (-9.1, 6.7), (-9.3, 10.9), (-15.3, 10.6)]), 0, 15.2),
        roof([(-14.8, 6.3), (-9.1, 6.7), (-9.3, 10.9), (-15.3, 10.6)], 15.2, 1.2, 90, 'skillion'),
        h.part(s.ring([(-8.7, 0.6), (2.6, 2.5), (3.7, -5.2), (6.7, -4.6), (4.6, 7.0), (-8.6, 4.7)]), 0, 9.4),                                            # terraces round the court
        h.part(s.ring([(-9.1, -6.8), (-5.9, -6.9), (-6.2, 1.2), (-9.0, 0.8)]), 5.0, 9.4),                                                             # the glass passage
        # the garden wing: walls, the two slopes of its roof, the lantern
        h.part(s.ring([(-15.3, 10.8), (-9.2, 10.9), (-8.6, 4.7), (4.5, 7.1), (3.8, 11.8), (13.3, 13.3), (12.6, 19.9), (8.3, 19.5), (-8.6, 16.4), (-16.2, 15.9)]), 0, 11.6),
        roof([(-15.6, 11.6), (11.5, 15.4), (11.5, 20.5), (-8.5, 17.0), (-16.3, 16.5)], 11.6, 1.9, 98, 'skillion'),
        roof([(-9.2, 5.0), (4.4, 7.2), (3.8, 11.8), (13.2, 13.3), (13.0, 15.6), (-9.6, 12.4)], 11.6, 1.9, 278, 'skillion'),
        h.part(s.ring(ring), 11.0, 16.0),
        roof([(a * 1.1, 9 + (o - 9) * 1.1) for a, o in ring], 16.0, 1.0, 0, 'pyramidal'),
        h.part(s.ring([(8.4, 17.3), (12.8, 17.3), (11.4, 29.3), (7.7, 29.5)]), 0, 12.7),                                                                # its north-east arm
        roof([(8.1, 15.0), (13.1, 15.0), (11.7, 29.8), (7.4, 29.9)], 12.7, 1.0, 0),
        h.part(s.ring([(-16.2, 15.9), (-8.6, 16.4), (8.3, 19.5), (7.9, 25.5), (-16.4, 21.4)]), 0, 3.8),                                                # garden terrace
    ]
    o = [s.ring([(-18.2, -18.9), (5.7, -18.9), (4.6, -5.0), (6.7, -4.6), (4.6, 7.0), (3.8, 11.8), (13.3, 13.3), (11.4, 29.3), (7.7, 29.5), (7.9, 25.5),
                 (-16.4, 21.4), (-15.3, 9.5), (-19.6, 9.5)]),
         s.ring([(-6.7, -7.2), (3.7, -5.1), (2.6, 2.5), (-8.7, 0.6), (-14.4, 1.0), (-13.8, -6.6), (-7.0, -6.5)])]
    return {'o': o, 'p': p, 'v': 118, 'g': [
        '###########',
        '###########',
        '#.........#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#..#.#.#.#.',
        '#..#.#.#.#.',
        '#..########']}
