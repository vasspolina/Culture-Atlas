"""Musée de la Photographie et des Arts Visuels, Rue Larache, old medina of Casablanca.

Tadao Ando, with the Moroccan architects H+E Architecture (Houda Aourarhi); designed from 2016, built by about 2020
on the ruins of the 19th-century Foundouk Lebbadi, opened 23 June 2026. Le360 and Diptyk say it stands on narrow Rue
Larache a few steps from La Sqala. Its walls are rubble stone and render, not Ando's planned bare concrete. Exhibitions
run over three floors, the lowest lit from above through an oval opening in the slab.

Sources: a Le360 street photograph of the facade (a long rendered wall, a glass shopfront along the ground, two
horizontal window slots under thin canopies, flat top); Le360 and Diptyk interior photographs (bare concrete, a light
well through the floors); Esri World Imagery of Rue Larache. OpenStreetMap maps no building here, and the record's pin
is the midpoint of the street. The aerial view shows one new flat-roofed block on the west side of Rue Larache, 20 m
south-west of the pin: a grey roof with a round skylight about 5 m across at its middle (over the light well), a
lower wing behind it with two small round skylights, and a lighter strip of lower roof along the street. That block is
taken to be the museum; no published plan confirms it.

Published: the street, the three floors, 870 m² planned (Le360) or 2,000 m² (Diptyk) of floor. Estimated: every
dimension, from the aerial view (frontage about 27 m, depth about 20 m, back wing about 19 by 9 m) and every height,
from the facade photograph against a parked car (street range about 8 m, main block 10.5 m, back wing 9 m).

along: north-east, with Rue Larache and the facade; out: square to it, south-east towards the street (out = -4 is
the facade line, negative values lie inside the block).
"""


def draw(h):
    s = h.site(35)
    P = h.part
    parts = [
        # the whole lot up to the street range's roof: the lighter strip along Rue Larache and at the north-east end
        P(s.box(-29, -2, -24, -4), 0, 8),
        # the main block behind it, grey roof
        P(s.box(-28.5, -5, -24, -8), 8, 10.5),
        # the round skylight over the light well
        P(s.circle(-15.6, -16.5, 2.5), 10.5, 11.1, 0.6, 'dome'),
        # the back wing, a little lower, with two small round skylights
        P(s.box(-27, -8.5, -33, -24), 0, 9),
        P(s.circle(-18.6, -28.6, 1.4, 24), 9, 9.5, 0.5, 'dome'),
        P(s.circle(-23.2, -28.6, 1.4, 24), 9, 9.5, 0.5, 'dome'),
        # the glass shopfront in its grey frame, standing a little proud of the wall
        P(s.box(-27, -9, -4, -3.7), 0, 3.4),
        # the canopies over the two window slots on the facade, as thin shelves
        P(s.box(-27, -4, -4, -3.5), 3.6, 3.8),
        P(s.box(-26, -6, -4, -3.5), 6.4, 6.6),
    ]
    o = [s.ring([(-29, -4), (-2, -4), (-2, -24), (-8.5, -24), (-8.5, -33), (-27, -33), (-27, -24), (-29, -24)])]
    g = [
        '...........',
        '###########',
        '#.........#',
        '#..######.#',
        '#.........#',
        '#.#######.#',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 305, 'g': g}
