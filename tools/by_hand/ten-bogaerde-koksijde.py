"""De Schuur, the arts centre in the abbey barn of Ten Bogaerde, Ten Bogaerdelaan 10, Koksijde.

The barn dates from the 13th century; Govaert & Vanhoutte Architects made it the arts centre in 2014-2016 (koksijde.be, archilovers.com).
Only the south part of the barn is roofed, 67 m long under one tiled gable roof; the high old gable walls still run the full
width of the first barn, so behind the roof they stand free over an open terrace.
Measured: plan from OpenStreetMap and the Flemish orthophoto; heights from the Flemish 1 m surface model (flown 2013-2015, before
the conversion): ridge 9.6 m over the yard, eaves about 4.7 m, gable walls about 10 m. Photographs show the same roof today.
Estimated: thickness of the walls, slopes of the gables' ends, the low block at the west end (3.6 m, there before the conversion and
still seen from above). Left out: the restaurant, the houses and the other farm buildings, the steel entrance screen, the garden walls.
`along` runs with the barn (bearing 80.6) toward the entrance gable; `out` runs square to it, south to the yard; measured from the pin.
"""


def draw(h):
    s = h.site(80.6, 51.0921, 2.6336)
    P = h.part
    N, S = 350.6, 170.6
    p = [P(s.box(-55.6, 10.2, -16.1, -4.4), 0, 9.6, 4.9, 'gabled')]
    p[0][5] = S
    # The gable walls at both ends: up along the roof, level, then down to the lost north eaves
    for a0, a1 in ((10.2, 11.3), (-56.8, -55.6)):
        q = P(s.box(a0, a1, -10, -4), 0, 10.4, 5.4, 'skillion')
        q[5] = S
        p.append(q)
        p.append(P(s.box(a0, a1, -21.4, -10), 0, 10.2))
        q = P(s.box(a0, a1, -27, -21.4), 0, 10, 5.8, 'skillion')
        q[5] = N
        p.append(q)
    # Buttresses on the entrance gable
    for o in (-21.4, -16.1, -10.8):
        p.append(P(s.box(11.3, 12.4, o, o + 1.2), 0, 9))
    # The low block between the walls at the west end
    p.append(P(s.box(-55.6, -46, -27, -16.1), 0, 3.6))
    out = [(-56.8, -27), (11.3, -27), (11.3, -4), (-56.8, -4)]
    # The entrance gable: roof on the left, the wall level to the right, the big arched door.
    mark = ['...##......',
            '..########.',
            '.#########.',
            '.##.######.',
            '####.#.#.##',
            '####.#.#.##',
            '#..##.#.###',
            '#..########',
            '#..########']
    return {'o': [s.ring(out)], 'p': p, 'v': 288, 'g': mark}
