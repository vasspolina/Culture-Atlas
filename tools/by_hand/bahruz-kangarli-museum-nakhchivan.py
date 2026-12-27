"""Bahruz Kangarli Museum, Nakhchivan: a two-storey pink brick house with yellow trim on the north-east corner of the
crossing of Ataturk and Istiglal streets, built in 1897 as a girls' school and rebuilt in 2013 (English Wikipedia).

Sources: a photograph of the north side with the museum's name on it (Wikimedia Commons, "Bahruz Kangarli muzeyi", whose
own coordinates lie in the garden north of this house); one of the north-west corner (azerbaijan.travel); Esri World
Imagery for the roof. OpenStreetMap maps no building here.

Measured, on the satellite view: the roof, 31.6 by 15 m, hipped at both ends, and where the house stands. The satellite
view's streets agree with the map's. Estimated: the walls, set 0.9 m inside the roof's edge; the eaves (8.6 m) and the
ridge, from the storeys and doors in the photographs; how far the two ends of the north side stand forward and where they
break. The south side, on the street, is seen only from above.

`along` runs east with the street from the roof's south-west corner (bearing 87.3); `out` runs south.
"""


def draw(h):
    s = h.site(87.3, 39.2126, 45.411914)
    part = h.part
    L, D, w = 31.6, 15.0, 0.9
    walls = s.ring([(w, -w), (L - w, -w), (L - w, w - D), (22.6, w - D), (22.6, w - D + 1.0), (8.6, w - D + 1.0),
                    (8.6, w - D), (w, w - D)])
    p = [
        part(walls, 0, 8.6),
        part(s.ring([(w - .15, -w + .15), (L - w + .15, -w + .15), (L - w + .15, w - D - .15), (22.45, w - D - .15),
                     (22.45, w - D + .85), (8.75, w - D + .85), (8.75, w - D - .15), (w - .15, w - D - .15)]), 4.1, 4.9),  # the arched band
        part(s.box(0, L, -D, 0), 8.6, 9.1),                                    # the wide eaves
        part(s.box(0.1, L - 0.1, -D + 0.1, -0.1), 9.1, 11.7, 2.6, 'hipped'),
        part(s.box(14.2, 15.2, -8.4, -7.4), 11.0, 12.1),                       # chimney
        part(s.ring([(w, -8.6), (w - 0.7, -8.4), (w - 1.0, -7.5), (w - 0.7, -6.6), (w, -6.4)]), 4.6, 5.8),   # balcony on the west end
    ]
    return {
        'o': [walls],
        'p': p,
        'v': 145,
        'g': [
            '.#########.',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
        ],
    }
