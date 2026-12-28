"""Musee Nicolas Poussin, 3 rue Sainte-Clotilde, Les Andelys: a long two-storey house, flint and stone below and timber
framing above on the street, flint and stone all the way up on the garden, under one tiled roof with small dormers.

Sources: photographs (ville-andelys.fr, the street front; whichmuseum.co.uk, the garden front and garden);
OpenStreetMap, whose outline carries the museum's name; IGN aerial photograph and LiDAR HD. Measured: the outline with its
slight bend, 6.8 m at the eaves, 10.2 m at the ridge, the hipped north-west end. Estimated: the size of the dormers and their
places on the street side (read off one photograph). The low sheds against the north-west end and the timber building
across the garden are left out: no source says they are the museum.

Frame: h.site(142.5, 49.245987, 1.419709), the middle of the house: `along` runs south-east down the street front,
`out` runs south-west into the garden, in metres.
"""


def draw(h):
    s = h.site(142.5, 49.245987, 1.419709)
    P = h.part
    b = s.box

    def across(q):
        q[6] = 1
        return q

    p = [
        P(b(-9.3, 2.0, -3.6, 2.8), 0, 10.2, 3.4, 'hipped'),
        P(b(-6.0, 6.6, -3.5, 2.8), 0, 10.2, 3.4, 'gabled'),
        # the south-east end turns a little with the street
        across(P(s.ring([(6.5, -3.5), (10.7, -4.0), (11.6, 2.4), (6.7, 2.8)]), 0, 10.2, 3.4, 'gabled')),
    ]
    for a in (-5.0, -1.9, 3.0):         # dormers on the street
        p.append(P(b(a - .65, a + .65, -3.2, -1.0), 6.8, 9.0, 0.5, 'gabled'))
    for a in (-5.5, 6.0):               # and on the garden
        p.append(P(b(a - .65, a + .65, 0.6, 2.4), 6.8, 9.0, 0.5, 'gabled'))
    return {
        'o': [s.ring([(-9.3, -3.6), (6.5, -3.5), (10.7, -4.0), (11.6, 2.4), (6.7, 2.8), (-9.4, 2.8)])],
        'p': p,
        'v': 232,
        'g': [
            '.#########.',
            '###########',
            '##.##.##.##',
            '###########',
            '#.#.#.#.#.#',
            '#...#...#..',
            '#.#.#.#.#.#',
            '###########',
            '#..########',
            '#..########',
        ],
    }
