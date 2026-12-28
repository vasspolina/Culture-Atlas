"""The Dům umění (House of Art) of the Gallery of Fine Arts in Ostrava, Jurečkova 9 (František Fiala and Vladimír Wallenfels, opened 13 May 1926).

A brick building in the shape of a cross: a tall blank block over the entrance steps, the high top-lit hall running back from it, a blank gallery wing
to the south with a glazed clerestory along its roof, a two-storey wing with windows to the north, and a low range behind the hall.

Plan: OpenStreetMap way 463053039, which agrees to about half a metre with the state's surface model and aerial. Heights: measured, from the state's open
surface model (CUZK, 0.5 m cells) above the paving in front: front block 17.5 m, hall 16.8 with side strips at 13.0, south wing 7.9 and its clerestory 11.8,
north wing 11.0 at the edge and 11.8 in the middle, back range 7.1. They agree with a square-on photograph of the front. The steps and the stone blocks
beside them (2.4 m) are read from the same model and the photographs. Left out: the canopies over the door, the roof railing and chimneys, and the low
building behind, a separate one. The planned annexe is not built.

`along` runs from the back to the front (bearing 65.8), `out` to the south-east along the front; both from the point given.
"""


def draw(h):
    s = h.site(65.8, 49.834049, 18.286806)
    P, box = h.part, s.box
    p = [
        P(box(3.0, 5.4, -6.9, 2.6), 0, 17.5),                    # the block over the entrance
        P(box(-25.2, 3.0, -5.1, 1.2), 0, 16.8),                  # the hall
        P(box(-26.0, -25.2, -5.1, 1.2), 0, 17.3),                # its end wall
        P(box(-25.8, 3.6, -7.5, -5.1), 0, 13.0),                 # the strips beside it
        P(box(-26.0, 3.4, 1.2, 3.1), 0, 13.0),
        P(box(-8.6, 3.8, -25.3, -7.5), 0, 11.8, .8, 'gabled'),   # the north wing
        P(box(-5.0, 4.5, 3.1, 34.2), 0, 7.9),                    # the south wing and its clerestory
        P(box(-3.4, 2.6, 3.1, 31.6), 7.9, 11.8),
        P(box(-26.1, -5.0, 3.1, 7.9), 0, 7.1),                   # the low range behind
    ]
    for a, z in ((6.4, 1.3), (7.2, .95), (8.0, .6), (8.8, .3)):  # the steps
        p.append(P(box(5.4, a, -6.2, 1.8), 0, z))
    for o0, o1 in ((-7.4, -6.2), (1.8, 3.0)):
        p.append(P(box(5.4, 8.2, o0, o1), 0, 2.4))
    o = s.ring([(-26.1, 7.9), (-26, -7.5), (-8.6, -7.5), (-8.6, -25.3), (3.8, -25.3), (3.8, -7.4), (8.8, -7.4), (8.8, 3), (4.5, 3),
                (4.5, 34.2), (-5, 34.2), (-5, 7.9)])
    g = ['.....####..',
         '.....####..',
         '.....####..',
         '####.####..',
         '#.#.#######',
         '#########.#',
         '###########',
         '#######.#.#',
         '######..###']
    return {'o': [o], 'p': p, 'v': 262, 'g': g}
