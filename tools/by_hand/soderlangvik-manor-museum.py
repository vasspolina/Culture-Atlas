"""Söderlångvik, Amos Anderson's manor house near Dragsfjärd, a museum of his life and collection since 1965. The old house got its upper floor and white
plaster in 1934-35 and the two low wings with their balustraded roof terraces in 1937-38 (soderlangvik.fi).

A two-storey block under a hipped roof, with a pedimented porch of four columns over a glazed room and a broad flight of steps on the garden side, and
a one-storey wing at each end. On the drive side a small porch.

Plan and heights are measured: the National Land Survey's open laser scans of 2017 and 2019 (kartat.kapsi.fi), about 2 points per square metre together,
over its aerial; OpenStreetMap way 1419094226 agrees, but for the front of the main block. Above the garden terrace in front: wing roofs 5.8 m,
balustrades 6.6, main eaves 8.7, ridge 12.3, the porch's ridge 10.4, the floor before its doors 1.65. The balcony floor (5.1 m) and the columns are scaled
from a square-on photograph. The drive behind lies about 1.4 m higher. Left out: the window balconies, the chimneys and the box on the ridge, and
the museum shop and cafe, which are other buildings.

`along` runs east-north-east with the garden front (bearing 75), `out` to the garden; both from the point given, in the middle of the main block.
"""


def draw(h):
    s = h.site(75, 60.033221, 22.433871)
    P, box = h.part, s.box
    p = [
        P(box(-9.3, 9.9, -6.6, 6.1), 0, 8.3),                         # the main block
        P(box(-9.7, 10.3, -7, 6.5), 8.3, 12.3, 3.6, 'hipped'),
        P(box(-3.4, 5.5, 6.1, 8.9), 0, 5.1),                          # the glazed room under the porch
        P(box(-3.7, 5.8, 6.1, 9.2), 8.1, 8.7),                        # the porch's beam and gable
        P(box(-3.9, 6, 1.4, 9.3), 8.7, 10.4, 1.7, 'gabled'),
        P(box(-3.4, 5.5, 8.9, 10.3), 0, 1.65),                        # the steps
    ]
    p[-2][6] = 1
    for i in range(5):
        p.append(P(box(-3.6, 5.7, 10.3 + .45 * i, 10.75 + .45 * i), 0, round(1.37 - .27 * i, 2)))
    for a in (-3.0, -.3, 2.4, 5.1):                                   # the columns
        p.append(P(s.circle(a, 8.55, .28, 12), 5.1, 8.1))
    t = .3
    for a0, a1, end in ((-22.9, -9.3, -22.9), (9.9, 24, 24 - t)):     # the wings and their balustrades
        p.append(P(box(a0, a1, -6.2, 5.9), 0, 5.8))
        p.append(P(box(a0, a1, 5.9 - t, 5.9), 5.8, 6.6))
        p.append(P(box(a0, a1, -6.2, -6.2 + t), 5.8, 6.6))
        p.append(P(box(end, end + t, -6.2 + t, 5.9 - t), 5.8, 6.6))
    p.append(P(box(-.9, 2.1, -8.6, -6.6), 5.2, 5.9))                  # the porch on the drive side
    for a in (-.7, 1.9):
        p.append(P(s.circle(a, -8.3, .2, 10), 0, 5.2))
    o = s.ring([(-22.9, -6.2), (-9.3, -6.2), (-9.3, -6.6), (9.9, -6.6), (9.9, -6.2), (24, -6.2), (24, 5.9), (9.9, 5.9), (9.9, 6.1), (5.7, 6.1),
                (5.7, 12.55), (-3.6, 12.55), (-3.6, 6.1), (-9.3, 6.1), (-9.3, 5.9), (-22.9, 5.9)])
    g = ['.....#.....',
         '...#####...',
         '..#######..',
         '..#.....#..',
         '..#.#.#.#..',
         '###########',
         '#.##.#.##.#',
         '#.##.#.##.#',
         '###########']
    return {'o': [o], 'p': p, 'v': 332, 'g': g}
