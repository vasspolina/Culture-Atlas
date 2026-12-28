"""Galleria Nazionale delle Marche, Palazzo Ducale, Urbino: the palace round its square court, the west front between the two round towers
(torricini) with its stack of loggias, the hanging garden behind its outer wall, the wing to the Castellare, and the long east range that runs on south.
The cathedral that touches the Castellare is another building and is left out, as is the covered way below the garden wall.

Plan: OpenStreetMap (relation 1794516), checked against the region's aerial of 2022, its 1:10,000 map and Esri's pictures of 2021 to 2025.
No open roof heights exist for the Marche. Heights are solved from two aerial photographs together (their viewpoints found from the mapped corners and
towers): the eaves stand 21.2 m above the piazza and the court, and the shadow on the piazza in Esri's picture of 18 Sep 2025 gives 21.1. The west front
goes down the slope below the piazza: its foot lies 27 to 35 m under the eaves in the two views, taken as 30. Counted from that foot: eaves 30, piazza,
court and south court 8.8, front eaves between the towers 27.3, tower galleries 28, spires 42.4, court cornice 24.5, garden 10.5 and its wall 17.7,
Castellare eaves 31.6. Good to about 1.5 m. The ground is drawn level at the foot of the west front, so the piazza side stands about 9 m too tall.
Estimated: ridges (32.5), widths of the set-back storeys over the court, sizes of the loggias, whose arches are drawn square, the low piece at the south-west.
Not drawn: the arcade of the court, which is seen only from above.

`along` runs north, `out` east.
"""
import math


def draw(h):
    s = h.site(0, 43.724344, 12.636471)
    r, box, part = s.ring, s.box, h.part

    def lean(ring, high, low, falls, base=None):          # falls: compass bearing the slope runs down to
        q = part(r(ring), low if base is None else base, high, high - low, 'skillion')
        q[5] = falls
        return q
    E, R, C, P = 30, 32.5, 24.5, 8.8                       # eaves, ridges, cornice of the court, court and piazza
    N, S, W, O = 9.3, -61.2, -28.6, 27.2                   # outer walls of the main block
    cn, cs, cw, co = -14.4, -39.7, -9.8, 10.5              # court
    rn, rs, rw, ro = .8, -50.5, -19.2, 19.5                # ridge lines
    x = 1
    # the front frame: t from the middle towards the south tower, d outwards
    TN, TS = (6.3, -50), (-17.2, -39.3)
    m = ((TN[0] + TS[0]) / 2, (TN[1] + TS[1]) / 2)
    L = math.hypot(TS[0] - TN[0], TS[1] - TN[1])
    u = ((TS[0] - TN[0]) / L, (TS[1] - TN[1]) / L)
    v = (u[1] * -1, u[0])                                  # outwards, west
    F = lambda t, d: (m[0] + t * u[0] + d * v[0], m[1] + t * u[1] + d * v[1])
    west = (math.degrees(math.atan2(v[1], v[0]))) % 360

    # walls of the four ranges, up to the cornice of the court; the long east range runs on south
    p = [part(box(cs, cn, W, cw), 0, C), part(box(cn, N, W, O), 0, C), part(box(S, cs, W, O), 0, C), part(box(cs, cn, co, O), 0, C),
         part(r([(S, 10.7), (S, O), (-89.4, 28), (-89.4, 10.9)]), 0, C), part(box(cs, cn, cw, co), 0, P)]
    # roofs: outer slopes on walls that go on to the eaves
    p += [lean([(S - x, W - x), (-21.2, W - x), (-9.5, rw), (rs, rw)], R, E, 270, C),
          lean([(S - x, W - x), (S - x, 9.7), (rs, ro), (rs, rw)], R, E, 180, C),
          lean([(N + x, W - x), (N + x, O + x), (rn, ro), (rn, rw)], R, E, 0, C),
          lean([(N + x, O + x), (-89.4, 29), (-89.4, ro), (rn, ro)], R, E, 90, C),
          lean([(rs, ro), (-89.4, ro), (-89.4, 9.9), (S - x, 9.7)], R, E, 270, C)]
    # inner slopes: down to the cornice on the west and south, to set-back storeys on the north and east
    p += [lean([(rs, rw), (rn, rw), (cn - .8, cw + .8), (cs + .8, cw + .8)], R, C, 90),
          lean([(rs, rw), (rs, ro), (cs + .8, co - .8), (cs + .8, cw + .8)], R, C, 0),
          lean([(rn, rw), (rn, ro), (-8.5, 16.8), (-8.5, cw - 5)], R, 30.5, 180, C),
          lean([(rn, ro), (rs, ro), (-43, 16.8), (-8.5, 16.8)], R, 30.5, 270, C)]
    for k, z in ((0, C), (3, 28)):
        a, o, t = cn - .8 + k, co - .8 + k, k * 1.1
        p += [lean([(a, cw - 1 - t), (a, o), (a + 3.4, o + 3.4), (a + 3.4, cw - 2.5 - t)], z + 1.1, z, 180, C),
              lean([(a, o), (cs - t, o), (cs - 1.2 - t, o + 3.4), (a + 3.4, o + 3.4)], z + 1.1, z, 270, C)]
    # block behind the west front, with the shafts of the loggias cut into it
    front = [(N, W), (N, -51), F(-2.4, .9), F(-2.4, -.8), F(2.4, -.8), F(2.4, .9), (-20.5, -38.4), (-20.5, W)]
    p += [part(r(front), 0, 27.3),
          lean([(10, -51.6), F(0, 1.7), (-21.3, -38.2), (-9.5, rw), (rn, rw)], R, 27.3, west),
          lean([(-21.3, -38.2), (-21.3, W - x), (-9.5, rw)], R, 28.6, 180, 27.3),
          lean([(10, -51.6), (10, W - x), (rn, rw)], R, 28.6, 0, 27.3)]
    f = lambda t0, t1, d0, d1: r([F(t0, d0), F(t1, d0), F(t1, d1), F(t0, d1)])
    p += [part(f(-3.2, -2.4, .7, 2.4), 0, 27.6), part(f(2.4, 3.2, .7, 2.4), 0, 27.6)]
    p += [part(f(-2.4, 2.4, -.8, 2.4), z0, z1) for z0, z1 in ((6, 7.5), (10.4, 11.6), (17.4, 18.4), (24, 28.3))]
    # the two towers
    for a, o in (TN, TS):
        p += [part(s.circle(a, o, 3.6, 24), 0, 26.6), part(s.circle(a, o, 4.5, 24), 26.6, 29), part(s.circle(a, o, 2.5, 20), 29, 35.4),
              part(s.circle(a, o, 2.9, 20), 35.4, 42.4, 7, 'cone')]
    # terrace south of the towers, and the block that stands forward beyond it
    p += [part(r([(-20.5, -39), (-33.6, -37.4), (-33.4, W), (-20.5, W)]), 0, 12),
          part(r([(-33.6, -37.4), (-42.7, -37.1), (-42.5, W), (-33.4, W)]), 0, 29.4),
          lean([(-32.7, -38.2), (-38.1, -31), (-38.1, rw - 6), (-32.7, W - x)], 31.6, 29.4, 0), lean([(-43.6, -38), (-38.1, -31), (-38.1, rw - 6), (-43.4, W - x)], 31.6, 29.4, 180),
          lean([(-32.7, -38.2), (-43.6, -38), (-38.1, -31)], 31.6, 29.4, 270)]
    # hanging garden behind its wall
    p += [part(r([(8.9, -47.4), (9.3, -22), (27.1, -21.9), (30.1, -25), (35.7, -25.1), (39.9, -38.9)]), 0, 10.5),
          part(r([(9.2, -52), (8.9, -47.4), (39.9, -38.9), (41.4, -41)]), 0, 17.7)]
    # wing to the Castellare, and the Castellare
    p += [part(r([(N, -22), (27.1, -21.9), (30.1, -25), (35.7, -25.1), (38, -7), (34.9, -7.9), (N, -7.9)]), 0, 30.6),
          lean([(N, -22.9), (36, -22.9), (40, -15), (rn, -15)], 33.4, 30.6, 270), lean([(N, -7), (37, -7), (40, -15), (rn, -15)], 33.4, 30.6, 90)]
    cast = [(35.7, -25.1), (39.9, -38.9), (41.4, -41), (58.2, -35), (53.5, -19.3), (47.6, -3.2), (34.9, -7.9)]
    p += [part(r(cast), 0, 31.6), part(r([(38.6, -42.3), (59.3, -35.4), (48, -2.3), (34, -7.4)]), 31.6, 34.6, 3, 'hipped')]
    # low piece at the south-west
    p += [lean([(S, W), (S, -13), (-76, -13), (-76, W)], 16, 13.5, 180, 0)]
    ground = [(58.2, -35), (53.5, -19.3), (52.4, -19.8), (47.6, -3.2), (34.9, -7.9), (9.3, -7.9), (9.4, 26.7), (-89.4, 28), (-89.4, 10.9), (S, 10.7), (S, -13), (-76, -13),
              (-76, -28.2), (-42.5, -28.6), (-42.7, -37.1), (-33.6, -37.4), (-20.5, -39.2), (-20, -40.9), (-17.3, -42.6), (-13.2, -41.8), (-3.5, -46.4), (1.7, -48.8),
              (2.9, -52), (6.3, -53.5), (9.2, -52.6), (10.9, -50.5)]
    return {'o': [r(ground)], 'p': p, 'v': 68,
            'g': ['.#.......#.',
                  '.#.......#.',
                  '###.....###',
                  '###########',
                  '.#..###..#.',
                  '.#..#.#..#.',
                  '.#..###..#.',
                  '.#..#.#..#.',
                  '.#..###..#.',
                  '.#..#.#..#.',
                  '.####.####.']}
