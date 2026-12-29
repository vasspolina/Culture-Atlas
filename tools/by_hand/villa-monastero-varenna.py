"""Villa Monastero, Varenna: a long, low villa on Lake Como, two houses of one height in line, with tile roofs, two short wings towards the hill, and a
loggia of three arches at the water, joined to the first floor by a bridge.

Outline: the region's town map, checked against the aerials of 2015, 2018 and Esri's. The hips, ridges and valleys are read off the aerial of 2018.
Measured by the town map: walls 12.2 m above the terrace on the lake side. A photograph of the whole front from the lake gives 12.2 m as well, from the
front's length of 62 m, and puts the ridges at about 15 m.
Read off that photograph: the loggia, its terrace at 6 m and its parapet at 7 m, both above the garden. The town map gives the loggia 9 m, but from the
water. The ground is drawn level: the road behind the villa is in truth 16 m higher than the terrace.
Estimated: the width of the bridge, the thickness of slabs and piers.
Not drawn: chimneys, balconies, the garden, its stairs, columns and statues.

`along` runs south-east down the shore, `out` south-west to the lake.
"""


def draw(h):
    s = h.site(141, 46.0076, 9.288)
    r, box, part = s.ring, s.box, h.part
    E, R = 12.2, 14.9

    def lean(ring, falls):
        q = part(r(ring), E, R, R - E, 'skillion')
        q[5] = (falls + 141) % 360               # 0 falls south-east (along), 90 to the lake (out)
        return q
    walls = [(-33.9, .4), (-23.2, 2), (-6.1, 3.1), (-5.8, .6), (27.5, .6), (27.9, -10.4), (27, -10.5), (26.9, -13.3), (22.2, -13.3), (22.2, -11.1), (-9.3, -11.1),
             (-8.7, -15.9), (-16, -17), (-16.5, -13.1), (-21.1, -13.7), (-21.9, -8.1), (-32.3, -9.6)]
    p = [part(r(walls), 0, E)]
    # north house: ridge n1 to n2; J is where the ridges and valleys of the wings meet it
    A, B, C, G = (-34.9, 1), (-5.4, 4), (-33.2, -10.8), (-22.2, -9.2)
    n1, n2, J, V, S = (-27, -5), (-5.4, -2.9), (-11.5, -3.6), (-16.4, -14.2), (-7.6, -11.9)
    K, L, M, P = (-22, -14.7), (-16.8, -18), (-7.8, -16.8), (-12, -13.4)
    p += [lean([A, B, n2, n1], 95.7), lean([A, n1, C], 187), lean([C, n1, J, G], 277),
          lean([G, J, K], 180), lean([K, J, V], 270),
          lean([V, J, P, L], 180), lean([L, P, M], 277), lean([M, P, J, S], 0),
          lean([S, J, n2, (-5.4, -11.9)], 270)]
    # south house
    p += [lean([(-5.4, 1.5), (28.6, 1.5), (22.6, -5.2), (-5.4, -5.2)], 90), lean([(-5.4, -11.9), (-5.4, -5.2), (22.6, -5.2), (28.8, -11.9)], 270),
          lean([(28.6, 1.5), (28.8, -11.9), (22.6, -5.2)], 0)]
    # loggia at the water, with the bridge to it
    t = [(-10.2, 11), (-1.2, 11), (-1.2, 14.8), (-10.2, 14.8)]
    p += [part(r(t), 0, .3), part(r(t), 5.2, 6), part(box(-6.4, -4.3, .6, 11), 5.4, 6)]
    p += [part(box(a, a + .6, o, o + .6), .3, 5.2) for a in (-10.2, -7.4, -4.6, -1.8) for o in (11, 14.2)]
    rim = part(r(t), 6, 7)
    rim[0].append(box(-9.9, -1.5, 11.3, 14.5))
    p.append(rim)
    return {'o': [r(walls), r(t)], 'p': p, 'v': 62,
            'g': ['.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.###.#.#',
                  '###########',
                  '...#####...',
                  '...#.#.#...',
                  '...#.#.#...',
                  '...#####...']}
