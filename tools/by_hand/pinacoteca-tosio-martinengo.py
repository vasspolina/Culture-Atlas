"""Palazzo Martinengo da Barco, Pinacoteca Tosio Martinengo, Piazza Moretto 4, Brescia: a palace of two storeys on the square, with a higher L-shaped
block behind it, round a court that a wall with a gate closes from the side street.

Outline: the region's town map, checked against the aerials of 2015 and 2018 (OpenStreetMap draws it about 2 m too far north and west).
Measured by the town map, above the street: front range 12.25 m at the eaves, ranges on the court 12.6 m, higher block 16.4 m. A photograph taken square
to the front gives 12.2 m from the front's length. The step up to the higher block, and all ridges and hips, show in the aerial of 2015.
Read off a photograph of the side street: the wall with the gate, about 6.8 m.
Estimated: slopes of the roofs (ridges 15.7 m in front, 19.1 m behind), depth of the eaves.
Not drawn: the arches round the court, plant and roof lights on the roofs, and the range along the street behind, which the town map keeps apart.

`along` runs south-west with the front, `out` north-west to the square.
"""


def draw(h):
    s = h.site(203, 45.534654, 10.225965)
    r, box, part = s.ring, s.box, h.part

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, high - low, 'skillion')
        q[5] = (falls + 203) % 360               # 0 falls along, 90 to the square (out)
        return q
    E, R, C, T, H, Q = 12.25, 15.7, 12.6, 14, 16.4, 19.1
    front = [(-17.1, 4.4), (-15, 4.4), (-14.6, 6.4), (-3.8, 6.1), (-3.3, 1), (14.2, .6), (13.5, 19.6), (-16.8, 19.6)]
    high = [(-14.6, 6.4), (-3.8, 6.1), (-5, -13.3), (11.9, -14.3), (11.2, -28.7), (-15.7, -27.2), (-15.6, -20.3), (-16.4, -19.7)]
    p = [part(r(front), 0, E), part(r(high), 0, H),
         part(r([(-3.8, 6.1), (-5, -13.3), (.2, -13.3), (.2, 1), (-3.3, 1)]), 0, C),
         part(r([(-5, -13.3), (11.9, -14.3), (15.4, -28.8), (14.7, -9.8), (-.3, -9.3)]), 0, C),
         part(r([(11.9, -14.3), (11.2, -28.7), (15.4, -28.8), (14.7, -9.8)]), 0, C)]
    # front range: hipped, cut by the higher block behind
    a, b = (-8.3, 10.3), (5.5, 10.3)
    p += [lean([(-17.7, 20.4), (14.4, 20.4), b, a], E, R, 90), lean([(14.4, 20.4), b, (15, -.2)], E, R, 0),
          lean([(-17.7, 20.4), (-17.9, 3.8), (-14.7, 3.8), (-14.6, 6.4), (-12, 6.4), a], E, R, 180),
          lean([a, b, (15, -.2), (.5, .2), (-3.8, 4.6), (-3.8, 6.1), (-12, 6.4)], E, R, 270)]
    # lean-to roofs round the court and along the street
    p += [lean([(.5, .2), (-3.8, 4.6), (-4.8, -13), (.5, -8.7)], C, T, 0), lean([(.5, -8.7), (-4.8, -13), (11.9, -14.2), (15.4, -9)], C, T, 90),
          lean([(15.4, -9), (11.9, -14.2), (11.2, -28.7), (16.2, -28.8)], C, T, 0)]
    # higher block: hipped L
    k, m, n = (-9.8, -21), (5.8, -21.5), (-9.4, .4)
    N, M, S, V, U, W = (-16.6, -28), (12, -29.5), (12.7, -13.5), (-4.2, -12.5), (-3, 6.9), (-15.6, 7.2)
    p += [lean([N, M, m, k], H, Q, 270), lean([M, S, m], H, Q, 0), lean([S, V, k, m], H, Q, 90),
          lean([V, U, n, k], H, Q, 0), lean([U, W, n], H, Q, 90), lean([W, N, k, n], H, Q, 180)]
    p.append(part(box(13.6, 14.3, -9.8, .7), 0, 6.8))                                                    # wall with the gate
    outline = [front[0], front[6 + 1], front[6], front[5], (14.7, -9.8), (15.4, -28.8), high[4], high[5], high[6], high[7], (-15, 4.4)]
    return {'o': [r(outline)], 'p': p, 'v': 88,
            'g': ['###########',
                  '###########',
                  '#.#.###.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '####...####',
                  '#.##...##.#',
                  '#.##...##.#',
                  '####...####']}
