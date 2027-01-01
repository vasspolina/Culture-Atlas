"""Museu Nacional da Escravatura, Morro da Cruz, Luanda, Angola. Founded in 1977 by the Instituto Nacional do
Património Cultural in the Capela da Casa Grande, the 17th-century chapel where enslaved people were baptised before
they were shipped, on a headland over the Mussulo lagoon.

A small white building under red tile roofs on a walled terrace: a square two-storey block with a pyramid roof, the
museum's name on its south-east face, and against its north-east side the low chapel wing, which ends in two gables:
one to the north-east over the chapel door, with the cross, and one turned to the south-east.
Sources: Esri aerial imagery at zoom 19 (the plan: the square roof about 7.4 m a side, turned 54 degrees from north,
and the wing beside it); photographs with the museum's name on the wall (momaa.org, welcometoangola.co.ao,
tripadvisor, a drone view on YouTube, vantourangola.com) and of the chapel front (welcometoangola.co.ao).
OpenStreetMap maps no building here, only the museum's node.

Published: none of the dimensions. Measured on the aerial view: the block 7.4 m square, the wing about 8.8 m by
6.5 m, set back from the block's south-east face. Read from the photographs: the block two storeys, eaves 7.3 m
(a little over four times the people standing at its door), roof to 10.2 m; the wing one storey, eaves 3.6 m, ridges
5.8 m (the chapel door is about 2.4 m). The cross gable's width is an estimate.

`along` runs north-east (bearing 54) from the middle of the square block through the chapel wing; `out` runs
south-east, towards the steps up from the car park. The record's pin is on the terrace about 6 m east of the wing.
"""


def draw(h):
    s = h.site(54, -8.958907, 13.104941)
    part = h.part
    p = []
    # The two-storey block under its pyramid roof.
    p.append(part(s.box(-3.7, 3.7, -3.7, 3.7), 0, 10.2, 2.9, 'pyramidal'))
    # The chapel wing: one ridge to the gable over the chapel door, and the cross gable at its end.
    p.append(part(s.box(3.7, 12.5, -7.3, -0.8), 0, 5.8, 2.2, 'gabled'))
    p.append(part(s.box(8.3, 12.5, -7.3, -0.8), 0, 5.8, 2.2, 'gabled'))
    o = s.ring([(-3.7, -3.7), (3.7, -3.7), (3.7, -7.3), (12.5, -7.3), (12.5, -0.8), (3.7, -0.8), (3.7, 3.7), (-3.7, 3.7)])
    g = [
        '...........',
        '...#.......',
        '..###......',
        '.#####.....',
        '#######....',
        '#.....#.#..',
        '#.#.#.####.',
        '#.....#####',
        '#.#.#.#...#',
        '#.....#.#.#',
        '#######.#.#',
    ]
    return {'o': [o], 'p': p, 'v': 324, 'g': g}
