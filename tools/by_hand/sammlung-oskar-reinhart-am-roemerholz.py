"""Sammlung Oskar Reinhart "Am Roemerholz", Haldenstrasse 95, Winterthur: Maurice Turrettini's villa of 1915, the gallery he
added for Oskar Reinhart (1924-25) and the concrete link by Gigon / Guyer (1995-98).

A country house in the manner of a French manor: a long range with a steep tower-like roof over the entrance, a second,
smaller hipped wing beside it and a low wing at the east end. A stepped block of green-stained concrete joins it to the
gallery at the west, whose big hipped roof stands over lower rooms with glazed lanterns.

Measured: the plan of every roof and the ridges and eaves, from swisstopo's lidar surface less its terrain (2024, 0.5 m)
and aerial photograph; checked against the architects' north elevation drawing (gigon-guyer.ch), from which the heights
of the lanterns, chimneys, finial and concrete boxes are taken. OpenStreetMap's outline (way 73252928) is right in plan
but about 1 m wide of the roofs to the south; the lidar is followed.
The ground falls some 3.5 m to the west: all heights here are above the entrance court, so that the roofs stand at their
true levels to one another, and the gallery's basement is not shown.
Estimated: the dormers. Seen: the entrance court from the north and from the east, the north elevation, the aerial view;
the garden side only from above.

`along` runs east-south-east with the long range (bearing 117), `out` runs downhill to the garden, south-south-west.
"""


def draw(h):
    s = h.site(117, 47.51139, 8.73163)
    part, box = h.part, s.box
    p = []

    def block(a0, a1, o0, o1, eave, ridge=None, shape='hipped', over=.5):
        """Walls to the eave, and a roof that hangs a little over them."""
        p.append(part(box(a0 + over, a1 - over, o0 + over, o1 - over), 0, eave))
        if ridge:
            p.append(part(box(a0, a1, o0, o1), eave - .2, ridge, round(ridge - eave, 2), shape))

    # The villa: the range along the garden, the wing at its west end, the entrance under its steep roof, the low east wing.
    block(0, 25.6, 7.4, 17.9, 7.8, 13.2)
    block(.4, 8.9, .1, 17.9, 7.4, 13.2)
    block(13.1, 25.4, .8, 16.4, 7.4, 17.4)
    block(16, 36, 1.2, 15.2, 4.6, 11.4)
    p.append(part(box(8.4, 13.6, 4.2, 9), 0, 6.8))
    p.append(part(s.circle(19.2, 7.6, .14, 8), 16.8, 19.4))
    # Chimneys.
    for a, o, w, d, top in ((4.5, 6.6, 2.6, .8, 14.5), (12.6, 10.6, 2.8, .9, 14.5), (8.2, 12.8, .7, .7, 14.4), (30.6, 6, 1.5, .8, 12.7)):
        p.append(part(box(a - w / 2, a + w / 2, o - d / 2, o + d / 2), 7, top))
    # Dormers: one over the entrance, one on the wing beside it, four small ones to the garden.
    for a, o0, o1, base, top in ((19.2, 1.8, 4.5, 9, 10.8), (4.6, 1.3, 4, 8.7, 10.6)):
        p.append(part(box(a - 1.2, a + 1.2, o0, o1), base, top, .8, 'gabled'))
    for a in (5.2, 11.8, 16.2, 21.6):
        p.append(part(box(a - .8, a + .8, 14.6, 17), 8.6, 10.2, .7, 'gabled'))

    # The passage and the concrete link: two boxes to the court, two higher ones behind.
    p.append(part(box(-3.4, .9, -.6, 12.4), 0, 4.9))
    p.append(part(box(-3.6, 2, -17.4, 0), 0, 5.1))
    p.append(part(box(-9.8, -3.6, -18.2, -.8), 0, 4.2))
    p.append(part(box(-2.4, .9, -16, 0), 5.1, 7.8))
    p.append(part(box(-8.7, -2.4, -16.2, -2), 4.2, 6.3))

    # The gallery: the great hall and, round it, the lower rooms with their lanterns.
    p.append(part(box(-27.8, -9.8, -18.4, .4), 0, 4.2))
    p.append(part(box(-28.3, -9.6, -18.6, -9), 4.1, 5.5, 1.3, 'mansard'))
    p.append(part(box(-25.8, -12, -15.9, -11), 5.2, 7.3, 1.8, 'mansard'))
    p.append(part(box(-27.8, -9.8, -1.6, .4), 4.2, 4.9))
    block(-27.4, -10.2, -11.2, -.9, 8.5, 11.9)
    p.append(part(box(-34.4, -27.4, -11, -1.4), 0, 3.4))
    p.append(part(box(-35, -27.4, -11.4, -1), 3.3, 5.5, 2.2, 'mansard'))
    p.append(part(box(-33.2, -28.6, -8.2, -3.2), 5.2, 7.2))
    p.append(part(box(-28.2, -27.4, -11.8, -11), 0, 9.7))

    outline = s.ring([(-34.4, -11), (-27.8, -11), (-27.8, -18.4), (-9.8, -18.4), (-9.8, -18.2), (-3.6, -18.2), (-3.6, -17.4), (2, -17.4),
                      (2, .6), (8.4, .6), (8.4, 4.2), (13.6, 4.2), (13.6, 1.3), (35.5, 1.3), (35.5, 14.7), (25.1, 14.7), (25.1, 17.4),
                      (.5, 17.4), (.5, 12.4), (-3.4, 12.4), (-3.4, .4), (-27.8, .4), (-27.8, -1.4), (-34.4, -1.4)])
    # The entrance: the steep roof with its finial, the smaller hipped wing beside it.
    mark = ['...#.......',
            '...#.......',
            '..###......',
            '..###...#..',
            '.#####.###.',
            '.##.##.#.#.',
            '###########',
            '.#.#.#.###.',
            '.#####.#.#.',
            '.##.##.###.',
            '.##.##.###.']
    return {'o': [outline], 'p': p, 'v': 207, 'g': mark}
