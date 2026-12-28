"""Musee des Beaux-Arts, 28 rue Gargoulleau, La Rochelle: the Hotel de Crussol d'Uzes, the bishop's palace built between 1773 and 1777, a
museum since 1844 (pop.culture.gouv.fr, museo M0825). Shut for repairs since 2018; the museum's site shows the roofs under repair in 2022. The garden extension is not
built and is not drawn.

Four slate and zinc ranges round a paved court that a high wall with a carriage gate shuts off from the street; the tall range at the back,
between court and garden, has the galleries under a nearly flat roof.
Plan: OpenStreetMap's outline (the cadastre), which the IGN aerial confirms. Measured (IGN LiDAR HD, surface less terrain): back range 17.9 m
at the eaves and 18.6 m at the ridge, street and west ranges 14.8 m and 17.9 m, east range 14.6 to 17.2 m, small room in the west corner 4.8 m.
Estimated from a photograph of the gate: court wall 5.5 m, gate 7.2 m. Left out: the gallery's four rooflights, and the lower house to the west.
`along` runs east-south-east on the street (bearing 103), `out` south towards it, from 46.1621 N, 1.1518 W.
"""


def draw(h):
    s = h.site(103, 46.1621, -1.1518)
    b, r = s.box, s.ring
    p = [h.part(r([(-4, -15.5), (27.9, -15.1), (28.4, -6.8), (-3.9, -6.8)]), 0, 18.6, .8, 'gabled'),       # back range, on the garden
         h.part(r([(-2.5, -8), (10.4, -8), (11.1, 10), (-2, 12)]), 0, 17.9, 3.1, 'hipped'),                 # west range
         h.part(r([(-8.6, .6), (4, .6), (4, 11.1), (-8.3, 13)]), 0, 17.9, 3.1, 'gabled'),                   # street range
         h.part(r([(21.3, -6.8), (28.4, -6.8), (29.5, 7), (22.2, 8.3)]), 0, 17.2, 2.6, 'skillion')[:5] + [283, 0],   # east range
         h.part(b(10.4, 21.5, -7, -3.5), 0, 14.7),                                                         # court front of the back range
         h.part(r([(-8.6, -3), (-2.4, -3), (-2.4, .7), (-8.6, .7)]), 0, 4.8),
         h.part(r([(11.1, 9.2), (22.2, 7.5), (22.2, 8.3), (11.1, 10)]), 0, 5.5),                            # court wall
         h.part(r([(14.2, 8.4), (18.8, 7.7), (18.9, 8.9), (14.3, 9.6)]), 0, 7.2)]                           # gate
    # From the street: the two wings, the wall between them with its gate, and the back range over it.
    mark = ['...........',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####...####',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '#####.#####']
    o = [(-8.6, -2.7), (-2.3, -2.9), (-2.3, -5.2), (-3.9, -5.2), (-4, -15.5), (27.9, -15.1), (28.6, -3.1), (29.5, 7), (22.2, 8.3), (11.1, 10), (-8.3, 13)]
    return {'o': [r(o)], 'p': p, 'v': 0, 'g': mark}
