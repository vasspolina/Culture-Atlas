"""Zurab Tsereteli Art Gallery, Prechistenka 19: the Dolgorukov mansion, built in the 1780s and refaced after the fire of
1812, restored 1998 to 2001 for the gallery, with its rear court roofed in glass.

Sources: OpenStreetMap relation 8914103 (19/11 building 1) and its parts (centre 2 levels, wings 3), and relation 8914104
(building 2, the narrow glass-roofed strip on the west), whose outlines are kept; a photograph of the front from the
street (Flickr 55715861796); Esri World Imagery for the roofs and the glass. mos.ru describes the plan: a centre joined
to its side wings by colonnaded galleries on arcades.

Measured: the plan, and the lines of the glass roofs. Estimated: every height. The centre's cornice, 11.5 m, and the lower
cornice of the west wing, 9.8 m, are scaled from the photograph against the mapped width of the portico. The rear wings
and the glass (its peak at 15 m, the west strip at 6.5 m) are seen only from above, so their heights are guesses.

`along` runs north-east with the street front (bearing 51.5) from its west corner; `out` runs away from the street, into
the building.
"""


def draw(h):
    s = h.site(51.5, 55.741131, 37.592956)
    part = h.part
    outline = s.ring([(0, 0), (31.9, 0.3), (41.4, 0.2), (41.2, -1.7), (57.6, -1.7), (57.8, -0.1), (68.7, 0.2), (94.2, 0),
                      (96.8, 13.0), (103.1, 42.6), (103.8, 46.2), (82.0, 54.3), (80.0, 44.1), (42.0, 57.8), (41.9, 61.5),
                      (18.1, 61.4), (17.8, 26.4), (0.8, 26.0)])
    strip = s.ring([(9.6, 26.4), (17.8, 26.4), (18.0, 57.5), (15.0, 58.4)])
    p = [
        # The centre and its portico on the street.
        part(s.ring([(31.4, 0.3), (68.7, 0.2), (69.3, 14.3), (32.3, 14.4)]), 0, 14.3, 2.8, 'hipped'),
        part(s.ring([(42.3, 14.3), (69.3, 14.3), (69.2, 21.9), (42.3, 21.5)]), 0, 10.5),
        part(s.box(41.2, 57.7, -1.9, 0.3), 0, 0.8),
        part(s.box(41.2, 57.7, -1.9, 0.3), 10.0, 11.5),
        [[s.box(41.0, 57.9, -2.1, 8.0)], 11.5, 15.2, 3.7, 'gabled', None, 1],
        # The west wing: its street front, and the range running back.
        part(s.ring([(0, 0), (31.4, 0.3), (32.3, 14.4), (0.4, 14.4)]), 0, 11.8, 2.0, 'hipped'),
        part(s.ring([(0.4, 14.4), (17.8, 14.4), (17.8, 26.4), (0.8, 26.0)]), 0, 9.8),
        part(s.ring([(17.8, 14.4), (42.2, 14.4), (42.0, 57.8), (41.9, 61.5), (18.1, 61.4)]), 0, 12.6, 1.6, 'hipped'),
        # The east wing, the same.
        part(s.ring([(68.7, 0.2), (94.2, 0), (96.8, 13.9), (69.4, 14.3)]), 0, 11.8, 2.0, 'hipped'),
        part(s.ring([(75.7, 13.9), (96.8, 13.9), (103.8, 46.2), (82.0, 54.3)]), 0, 12.6, 1.6, 'hipped'),
        # The glass: the great court, rising to a peak, and the strip on the west.
        part(s.ring([(42.2, 21.5), (69.2, 21.9), (69.4, 14.3), (75.7, 13.9), (80.0, 44.1), (42.0, 57.8)]), 0, 10.0),
        part(s.ring([(42.2, 17.3), (72.6, 15.9), (79.8, 42.5), (42.0, 56.5)]), 10.0, 15.0, 4.2, 'pyramidal'),
        part(strip, 0, 6.5),
    ]
    for i in range(6):
        a = 42.2 + i * 2.9
        p.append(part(s.box(a - 0.55, a + 0.55, -1.8, -0.7), 0.8, 10.0))
    return {
        'o': [outline, strip],
        'p': p,
        'v': 141,
        'g': [
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
        ],
    }
