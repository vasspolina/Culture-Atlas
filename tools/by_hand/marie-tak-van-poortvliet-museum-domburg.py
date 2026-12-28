"""Marie Tak van Poortvliet Museum, Ooststraat 10a, Domburg: opened in 1994 as a copy of the exhibition hall wrecked in 1921
(Council of Europe cultural routes; Dutch buildings register: 1994).

A white timber box with a continuous band of windows under a thin flat roof that oversails, and a low flat-roofed wing
running south from it behind a front of rust-coloured panels. The wing ends in a small white canopy.

This is the museum as it stood until 31 August 2026, when it closed for renovation and new building work (its own site; a
new museum is due in summer 2027). Draw it again then: the register already shows a larger plan.

Sources: two photographs of the south-west side (marietakmuseum.nl; whichmuseum.com), the national aerial photograph (PDOK) and
the national height survey (AHN, 0.5 m). Measured: the roofs (hall 5.6 m, wing 3.3 m above the forecourt) and their edges; the
plan is OpenStreetMap's, from the older register. Estimated from the photographs: the foot of the window band (3.4 m), the
depth of the recess under it, the canopy. The north and east sides were seen from the air only.

Frame: h.site(67, 51.5634, 3.49827): `along` runs east-north-east with the hall, `out` south-south-east along the wing.
The record's pin lay about 50 m north-west, across the street.
"""


def draw(h):
    s = h.site(67, 51.5634, 3.49827)
    P, box = h.part, s.box
    p = [
        # the hall: boarded wall, the recess in its south front, the window band, the roof
        P(box(-5.0, 8.0, -7.3, .2), 0, 3.4),
        P(box(-5.0, -1.8, .2, .9), 0, 3.4),
        P(box(-4.9, 7.9, -7.2, .8), 3.4, 5.3),
        P(box(-5.3, 8.4, -7.7, 1.3), 5.3, 5.6),
        # the wing, its front in two planes, and the canopy at its end
        P(s.ring([(2.0, .2), (9.4, .2), (9.4, 7.2), (8.3, 7.2), (8.1, 11.8), (2.1, 11.8)]), 0, 3.2),
        P(box(1.5, 2.0, .9, 4.1), 0, 3.3),
        P(box(1.8, 2.2, 3.9, 12.1), 0, 3.4),
        P(box(2.2, 5.8, 11.8, 13.0), 2.8, 3.1),
    ]
    o = s.ring([(-5.0, -7.3), (8.0, -7.3), (8.0, .2), (9.4, .2), (9.4, 7.2), (8.3, 7.2), (8.1, 11.8), (1.8, 12.1), (1.8, 4.1), (1.5, 4.1),
                (1.5, .9), (-5.0, .9)])
    mark = ['########...',
            '#.#.#.#....',
            '#.#.#.#....',
            '########...',
            '#...#.#...#',
            '#...###.#.#',
            '#####.#####']
    return {'o': [o], 'p': p, 'v': 19, 'g': mark}
