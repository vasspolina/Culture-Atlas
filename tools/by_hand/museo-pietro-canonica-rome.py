"""Museo Pietro Canonica, the Fortezzuola of Villa Borghese, Rome: a 17th-century poultry house of the Borghese, given its mock castle walls at the end of the 18th
century (attributed to Antonio Asprucci), restored from 1926 by the sculptor Pietro Canonica as his home and studio. A low block of halls behind battlements,
a two-storey tiled house square to it, and the battlemented gate front that joins them across a garden court.

Measured: the outlines and levels of the low block and the house, the City of Rome's building volumes (2020): wall walk 58.2 and house eaves 64.7 m above sea. Zero is
the ground at the gate, about 53.5 (a mapped spot in the court is 53.76), so 4.7 and 11.2 m here. The ground falls about 2.4 m to the north-west, where the walls
stand taller than drawn.
Worked out from photographs with those as the scale, within about 1 m: gate front 6 m to the wall walk and 22.5 m long, its projecting middle, the corner turret.
Estimated: merlon spacing, roof slopes, the depth of the gate front. Left out: the low battlemented wall that closes the court on the north-east, two sheds in the court,
the roof lights of the halls, the sloping buttresses at the corners. No photograph of the north-west end was found: no merlons are drawn there.

Frame: h.site(38, 41.9151, 12.4863): `along` runs north-east with the gate front, `out` runs south-east, out through the gate.
"""


def draw(h):
    s = h.site(38, 41.9151, 12.4863)
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    b = lambda a0, a1, o0, o1, *a: h.part(s.box(a0, a1, o0, o1), *a)
    W, M = 4.7, 5.7                                        # wall walk and merlon tops of the low walls
    # low block of halls
    p = [r([(-13.4, -24.3), (-4, -24.3), (-4, -17), (6.1, -16.8), (5.8, 12.9), (-13.6, 12.9)], 0, W),
         b(-12.6, -4, -23.6, -16.2, W, 5.9, 1.2, 'hipped')]
    p += [b(-13.5, -13, -23.6 + i * 1.5, -22.7 + i * 1.5, W, M) for i in range(23)]
    p += [b(-10.9 + i * 1.5, -10 + i * 1.5, 12.4, 12.9, W, M) for i in range(6)]
    # turret on the south corner
    p += [b(-14, -11.8, 11.2, 13.4, 3.8, 6.9), b(-14.2, -11.6, 11, 13.6, 6.9, 7.6, .7, 'pyramidal')]
    # two-storey house
    p += [b(-3.6, 27, -24, -17.4, 0, 11), b(-4.1, 27.5, -24.6, -16.8, 11, 12.5, 1.3, 'hipped')]
    # gate front
    p += [b(-1.5, 8.5, 13.6, 14.6, 0, 6), b(10.7, 21, 13.6, 14.6, 0, 6), b(8.5, 10.7, 13.6, 14.6, 4.4, 6), b(-1.5, 6, 12.6, 13.6, 0, 6),
          b(6.9, 8.5, 14.6, 15.1, 0, 6.2), b(10.7, 12.3, 14.6, 15.1, 0, 6.2), b(8.5, 10.7, 14.6, 15.1, 4.4, 6.2)]
    p += [b(-1.4 + i * 1.17, -.7 + i * 1.17, 14.1, 14.6, 6, 7) for i in range(7)]
    p += [b(12.7 + i * 1.17, 13.4 + i * 1.17, 14.1, 14.6, 6, 7) for i in range(7)]
    p += [b(6.9 + i * 1.175, 7.6 + i * 1.175, 14.6, 15.1, 6.2, 7.3) for i in range(5)]
    return {
        'o': [s.ring([(-13.4, -24.3), (27, -24), (27, -17.4), (6.1, -17.4), (5.8, 13.6), (21, 13.6), (21, 14.6), (12.3, 15.1), (6.9, 15.1), (-1.5, 14.6), (-1.5, 12.9), (-13.6, 12.9)])],
        'p': p,
        'v': 312,
        'g': ['....#.#.#..',
              '#.#.#####.#',
              '###########',
              '####...####',
              '###.....###',
              '###.....###',
              '#.#.....#.#',
              '###.....###'],
    }
