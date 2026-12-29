"""Musee d'Art et d'Histoire Pissarro, 17 rue du Chateau, Pontoise: a middle-class house of the late 19th century on the site
of the medieval castle, above the Oise.

Brick and stone, two storeys under slate mansard roofs. A corner pavilion with a tall steep roof stands at the south-east,
a lower wing runs west from it along the garden front, and a plain block behind closes the north side.

Sources: photographs from the garden and from the entrance court (journees-du-patrimoine.com, tripadvisor.fr,
notesdemusees.blogspot.com, through image search); visitparisregion.com for the date; OpenStreetMap's outline; IGN's aerial
photograph and LiDAR HD heights. Measured: the outline, the pavilion's roof (15.5 m), the wing (11.5 m) and the north block
(10.8 m at its edge, 12.3 m in the middle). Estimated: the eaves (8.4 and 8.7 m), read from the photographs, and the
garden steps. Dormers and chimneys are left out.

Frame: h.site(117.8, 49.04823, 2.09995): `along` runs east-south-east with the garden front, `out` runs from the entrance court
to the garden (south-south-west), in metres.
"""


def draw(h):
    s = h.site(117.8, 49.04823, 2.09995)
    P = h.part
    p = [
        # north block, under a low roof
        P(s.box(-4.3, 6.0, -7.7, -0.3), 0, 8.4),
        P(s.box(-3.9, 5.6, -7.3, -0.3), 8.4, 10.8),
        P(s.box(-3.9, 5.6, -7.3, 1.5), 10.8, 12.3, 1.5, 'hipped'),
        # wing on the garden front
        P(s.box(-6.4, 1.0, -0.3, 5.4), 0, 11.6, 3.2, 'mansard'),
        # corner pavilion with its steep roof
        P(s.box(-0.1, 6.6, -2.5, 5.6), 0, 14.8, 6.1, 'mansard'),
        P(s.box(1.1, 5.4, -1.1, 4.2), 14.8, 15.6, 0.8, 'hipped'),
        # string courses at the eaves
        P(s.box(-6.7, 0.0, -0.6, 5.7), 8.1, 8.4),
        P(s.box(-0.4, 6.9, -2.8, 5.9), 8.4, 8.7),
        # garden steps
        P(s.box(-2.2, 0.0, 5.4, 6.8), 0, 0.3),
        P(s.box(-2.0, -0.2, 5.4, 6.2), 0, 0.7),
    ]
    return {
        'o': [s.ring([(-4.3, -7.7), (6.0, -7.7), (6.0, -2.5), (6.6, -2.5), (6.6, 5.6), (-0.1, 5.6), (-0.1, 5.4), (-6.4, 5.4),
                      (-6.4, -0.3), (-4.3, -0.3)])],
        'p': p,
        'v': 55,
        'g': [
            '.......##..',
            '......####.',
            '.####.####.',
            '######.##.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
