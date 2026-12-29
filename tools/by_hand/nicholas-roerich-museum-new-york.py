"""Nicholas Roerich Museum, 319 West 107th Street, New York: the end house of a row by Clarence F. True, sold in 1900
(daytoninmanhattan.blogspot.com).

A narrow town house with a bowed front of three storeys, a fourth storey set back behind the bow's balcony, and a steep tiled
roof between two stepped gables with one broad gabled dormer; flat roof behind, a lower wing to the yard. Because the lot to
its west was kept open, the long west wall is seen, with its bay window.

Measured, from NOAA's laser scan of 2017 (folder 9306), in metres above the sidewalk at the door: eaves 14.7, top of the steep
roof 19.7, dormer 18.4, flat roof 17.6 with its west parapet 18.4, yard wing 14.5, bow 11.9, top of the bay window 11.1. Outline
from OpenStreetMap (way 271205008), which agrees with the scan and the aerial.
Estimated from photographs: where the bay window begins (7.2), the dormer's width, the steps of the gables. The scan
finds the stacks on the gables at 21.1 and 22.1; they are chimneys and are left out. Also left out: balustrades, the porch
front with its brackets, a low hatch on the roof.

`along` runs east-south-east with the street (bearing 119), `out` runs to the street.
"""


def draw(h):
    s = h.site(119, 40.8029, -73.9691)
    part, box, ring = h.part, s.box, s.ring
    W, E = 2.0, 8.5
    front = part(box(W, E, .4, 4.1), 14.7, 19.7, 5, 'skillion')
    front[5] = 209
    p = [
        part(box(W, E, -14.2, .4), 0, 17.6),
        part(box(W, E, .4, 4.1), 0, 14.7),
        # The steep roof, its short back slope as a step, the dormer.
        front,
        part(box(W, E, -.4, .4), 17.6, 19.7),
        part(box(3.6, 7.0, 1.2, 3.8), 14.7, 17.0),
        part(box(4.3, 6.3, 1.2, 3.8), 17.0, 18.4),
        # The bow.
        part(ring([(W, 4.1), (E, 4.1), (E, 4.2), (7.8, 4.7), (6.6, 5.0), (5.2, 5.1), (3.8, 5.0), (2.7, 4.7), (W, 4.2)]), 0, 11.9),
        # The west parapet and the bay window below it.
        part(box(W, W + .4, -14.2, -.6), 17.6, 18.4),
        part(ring([(W, -.9), (1.2, -.4), (1.2, 1.7), (W, 2.2)]), 7.2, 11.1),
        # The yard wing.
        part(ring([(4.7, -14.2), (4.6, -18.6), (5.3, -20), (8.4, -20), (E, -14.2)]), 0, 14.5),
    ]
    # The stepped gables at both ends.
    for a in (W, E - .5):
        p += [part(box(a, a + .5, -.8, 1.1), 17.6, 20.2),
              part(box(a, a + .5, 1.1, 2.2), 14.7, 19.0),
              part(box(a, a + .5, 2.2, 3.3), 14.7, 17.6),
              part(box(a, a + .5, 3.3, 4.1), 14.7, 16.2)]
    outline = ring([(W, -14.2), (4.7, -14.2), (4.6, -18.6), (5.3, -20), (8.4, -20), (E, -14.2), (E, 4.2), (7.8, 4.7), (6.6, 5.0),
                    (5.2, 5.1), (3.8, 5.0), (2.7, 4.7), (W, 4.2)])
    # The stepped gables, the dormer between them, the bowed front.
    mark = ['#...#...#',
            '#..###..#',
            '##.#.#.##',
            '#########',
            '#.#...#.#',
            '#########',
            '#.##.##.#',
            '#.......#',
            '#.##.##.#',
            '#.......#',
            '#.##.##.#']
    return {'o': [outline], 'p': p, 'v': 60, 'g': mark}
