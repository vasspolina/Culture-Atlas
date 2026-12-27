"""Carpet Museum of Iran, Laleh Park, Tehran: Abdol-Aziz Farmanfarmaian; opened 11 February 1978 (Wikipedia).

A long low stone box standing inside a concrete frame, as if on a loom: a row of piers all round, spread at the foot,
carries a deep roof beam, with a second bar crossing them below it and an open shaded gap between the bars and the wall. A
smaller storey of the same make stands on the roof towards the street, beside a lower raised roof over the hall.

Measured: the outline (74.4 by 55.9 m) from OpenStreetMap (way 566391422), which satellite imagery (Esri) confirms to
within a metre; the raised roofs from that imagery. Estimated from photographs: roof 8.6 m, upper storey 14 m, the depth
of the gap, and the spacing of the piers (about 5.3 m; their number was not counted). The arches between the piers are
drawn as straight bars. Seen: the entrance front, the whole from above in an old aerial photograph, and from the satellite.

`along` runs east-north-east with the entrance front (bearing 66.5), `out` runs to the park, south-south-east; 0, 0 is
the south corner.
"""


def draw(h):
    s = h.site(66.5, 35.7137724, 51.3906547)
    part, box = h.part, s.box
    p = []
    A, B = 74.4, -55.9
    p.append(part(box(-.3, A + .3, B - .3, .3), 0, .5))
    # The stone box, the porch cut into it, and the roof over all.
    p.append(part(s.ring([(3.4, B + 3.4), (A - 3.4, B + 3.4), (A - 3.4, -3.4), (32, -3.4), (32, -7.5), (21.5, -7.5), (21.5, -3.4), (3.4, -3.4)]), .5, 7))
    p.append(part(box(0, A, B, 0), 7, 8.6))
    # The lower bar of the frame.
    for r in ((0, A, -.8, 0), (0, A, B, B + .8), (0, .8, B + .8, -.8), (A - .8, A, B + .8, -.8)):
        p.append(part(box(*r), 4.9, 5.4))
    # The piers, a little spread at the foot. Each pair is one bar through the building, hidden inside it.
    for i in range(15):
        a = .4 + (A - .8) * i / 14
        for o0, o1 in ([(B - .9, -9), (-1.1, .9)] if i == 5 else [(B - .9, .9)]):
            p.append(part(box(a - .4, a + .4, o0, o1), 0, 7))
    for i in range(1, 11):
        o = B * i / 11
        p.append(part(box(-.9, A + .9, o - .4, o + .4), 0, 7))
    # The upper storey: walls set in under its own roof, the piers between, the skylight.
    a0, a1, o0, o1 = 35.3, 65.5, -48.6, -11.3
    p.append(part(box(a0 + 2, a1 - 2, o0 + 2, o1 - 2), 8.6, 12.8))
    p.append(part(box(a0, a1, o0, o1), 12.8, 14))
    for i in range(6):
        a = a0 + .5 + (a1 - a0 - 1) * i / 5
        p.append(part(box(a - .3, a + .3, o0 + .1, o1 - .1), 8.6, 12.8))
    for i in range(1, 6):
        o = o0 + (o1 - o0) * i / 6
        p.append(part(box(a0 + .1, a1 - .1, o - .3, o + .3), 8.6, 12.8))
    p.append(part(box(46.6, 52.6, -35, -27), 14, 14.9))
    # The lower raised roof beside it.
    p.append(part(box(8.6, 29, -36.5, -17.6), 8.6, 10.6))
    # The front: the upper storey over the loom's bars and piers.
    mark = ['....######.',
            '....#.#.##.',
            '....######.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [box(0, A, B, 0)], 'p': p, 'v': 315, 'g': mark}
