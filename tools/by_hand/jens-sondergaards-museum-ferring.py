"""Jens Soendergaards Museum, Ferring: the painter's wooden summer house by the North Sea, his from 1930, a museum since 1958 (lex.dk).

Boarded walls under gabled roofs: the long house east-west with a cross gable through it and reaching north; a low wing with two
roof lights running south; a second gabled house at its end; a flat link and a small gabled shed on the east.
Plan: OpenStreetMap's outline, split by the Esri picture of the roofs. Roof forms: the photographs from the south-east and along
the beach path (visitdenmark.com) and from the north (lemvigmuseum.dk). Heights are estimated from doors, windows and the slope
of the gables in them: eaves 2.3 m, ridge 4.8 m. The ground is uneven and drawn flat.
`along` runs with the long house, away from the sea (east), `out` south.
"""


def draw(h):
    s = h.site(87, 56.52588, 8.11871)
    p = []

    def add(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    # The long house, its cross gable, the lean-to in the corner.
    add(-9.8, 6.7, -5.3, 0, 0, 4.8, 2.5, 'gabled')
    add(-3.8, .8, -10.3, 0, 0, 4.8, 2.5, 'gabled')
    add(.8, 2.9, -7.8, -5.3, 0, 2.3)
    # The low wing with its two roof lights, and the house at its end.
    add(-9.8, -3.3, 0, 7.8, 0, 2.5)
    add(-8.4, -4.7, .9, 3.2, 2.5, 3.5, .9, 'gabled')
    add(-8.4, -4.7, 4.1, 6.4, 2.5, 3.5, .9, 'gabled')
    add(-9.8, -3.2, 7.8, 13.4, 0, 4.7, 2.4, 'gabled')
    # The flat link and the shed.
    add(6.7, 10.2, -5.3, -.1, 0, 2.3)
    add(5.8, 10.2, -7.8, -5.3, 0, 2.3)
    add(10.2, 13.4, -7.8, -2.6, 0, 3.8, 1.6, 'gabled')
    o = [s.ring([(-9.8, 13.4), (-3.2, 13.4), (-3.3, 0), (10.2, -.1), (10.2, -2.6), (13.4, -2.6), (13.4, -7.8), (5.8, -7.8),
                 (5.8, -5.3), (2.9, -5.3), (2.9, -7.8), (.8, -7.8), (.8, -10.3), (-3.8, -10.3), (-3.8, -5.3), (-9.8, -5.3)])]
    mark = ['...#.......',
            '..#########',
            '.##########',
            '###########',
            '#.#######.#',
            '#.###..##.#',
            '#####..####']
    # From the south-east, as in the photograph with the statue.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
