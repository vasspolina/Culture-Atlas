"""Museum of One Painting (Georgy Myasnikov), ulitsa Kirova 11, Penza: a one-storey 19th-century town house, its door at the
right end of the street front under a stepped, round-topped parapet and an iron canopy.

Sources: OpenStreetMap way 172774638 (the outline, kept); photographs of the street corner from the south-west
(Wikimedia Commons, Flickr 40883483760, the gallery's site); Esri World Imagery for the roof.

Measured: the plan, 17.3 by 10.5 m. Estimated: every height, from the doors in two photographs (cornice 4.4 m, parapet
6.2 m, ridge 6.8 m).

`along` runs north with the street front (bearing 9.8) from the south-west corner; `out` runs away from the street, so
the canopy and steps are at negative `out`.
"""


def draw(h):
    s = h.site(9.8, 53.183521, 45.016058)
    part = h.part
    b = s.box
    body = b(0, 10.5, 0, 17.3)
    p = [
        part(b(0.1, 10.4, 0.1, 17.2), 0, 4.1),
        part(body, 0, 0.7),
        part(b(-0.3, 10.8, -0.3, 17.6), 4.1, 4.4),            # the cornice
        part(b(-0.2, 10.7, -0.2, 17.5), 4.4, 6.8, 2.4, 'hipped'),
        part(b(-0.2, 3.3, -0.5, 1.4), 0, 4.4),                # the entrance bay
        part(b(-0.4, 3.5, -0.7, 1.6), 4.4, 5.6),
        part(b(0.5, 2.6, -0.7, 1.6), 5.6, 6.3, 0.7, 'round'),
        part(b(0.4, 2.9, -2.3, -0.5), 3.3, 3.9, 0.5, 'round'),    # the canopy
        part(b(0.3, 3.0, -1.7, -0.5), 0, 0.35),
        part(b(-1.5, 0, 2.2, 4.4), 0, 0.35),
        part(b(2.2, 2.9, 7.0, 7.8), 5.0, 7.1),                # chimneys on the south slope
        part(b(2.2, 2.9, 12.0, 12.8), 5.0, 6.9),
        part(b(4.8, 6.0, 4.6, 6.4), 6.2, 7.1),
    ]
    return {
        'o': [body],
        'p': p,
        'v': 50,
        'g': [
            '........##.',
            '..#######..',
            '.#######.#.',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#########.#',
        ],
    }
