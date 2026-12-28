"""Wiltz Castle, 35 rue du Château, Wiltz: begun in 1631 and finished in the 1720s, with a square tower and wing of the older castle
kept at the north corner. The National Brewing Museum is one of its tenants.

A long white wing of two and a half storeys between two pavilions under very steep slate roofs, a taller main block with a narrow
roof across its end, and low ranges that turn round a court to the gate. The north corner is a square tower with a flared slate
roof and a small lantern, and a lower wing beside it.

Sources: an aerial photograph from the north-west and one of the gate (visitluxembourg.com), a satellite picture, Luxembourg's
lidar survey of 2024 (0.5 m) and OpenStreetMap's outline. Measured: the plan, the eaves and most ridges. The survey has holes on the
steepest slate: the tops of the two pavilions (25 m), the roof of the south wing and the shape of the tower's lantern are
estimated from its nearest points and the photographs. The gate's arch is estimated. The dormers and chimneys are left out.

Frame: h.site(56, 49.96625, 5.93819) for the long wing, bearing 80.5 at the same point for the ranges and the tower, bearing 38 for
the main block. Zero is the floor of the court; the ground falls about 5 m lower north of the tower and south of the long wing, and those
lower walls are not drawn.
"""


def draw(h):
    LAT, LON = 49.96625, 5.93819
    s, w = h.site(56, LAT, LON), h.site(80.5, LAT, LON)
    lon, lat = s.at(13.3, -5.3)
    m = h.site(37.9, lat, lon)
    P, box = h.part, s.box

    def roof(f, a0, a1, o0, o1, eave, top, shape, way=None, base=0):
        q = P(f.box(a0, a1, o0, o1), base, top, top - eave, shape)
        q[5] = way
        return q

    def lean(f, pts, low, high, way, base=0):
        q = P(f.ring(pts), base, high, high - low, 'skillion')
        q[5] = way
        return q

    p = [
        # the long wing between its pavilions, and the bow on the garden
        roof(s, 74.6, 88.4, -16.6, -.1, 11.6, 25.0, 'hipped'),
        roof(s, 44.3, 74.6, -12.4, -1.9, 11.7, 18.5, 'gabled'),
        roof(s, 30.9, 44.3, -16.0, .3, 11.5, 25.0, 'hipped'),
        P(s.ring([(51.8, -1.9), (51.8, -.6), (52.1, .7), (52.9, 1.8), (54.1, 2.4), (55.4, 2.4), (56.6, 1.9), (57.5, 1.0), (58.0, -.2), (58.1, -1.9)]),
          0, 9.7),
        # the main block, the narrow roof across its end, the south wing
        roof(m, 0, 19.0, 0, 10.6, 13.0, 19.1, 'hipped'),
        roof(s, 27.0, 32.6, -11.8, .8, 16.4, 23.9, 'hipped'),
        P(box(14.3, 28.1, 2.5, 8.5), 0, 9.7),
        roof(s, 14.3, 28.1, 6.5, 18.7, 7.6, 13.4, 'hipped'),
        # the south range, bent once
        lean(w, [(-9.6, -4.1), (3.2, -4.1), (4.05, 1.95), (-9.6, 1.95)], 6.0, 10.8, 350.5),
        lean(w, [(-10.6, 1.95), (4.05, 1.95), (4.9, 8.0), (-10.6, 8.0)], 6.2, 10.8, 170.5),
        lean(m, [(-9.2, 0), (0, 0), (0, 5.2), (-12.5, 5.2)], 6.0, 10.8, 307.9),
        lean(m, [(-12.5, 5.2), (0, 5.2), (0, 10.4), (-15.8, 10.4)], 6.2, 10.8, 127.9),
        roof(w, -20.3, -10.6, 1.6, 11.6, 7.1, 11.9, 'hipped'),
        # the west range
        lean(w, [(-21.1, -12.4), (-13.8, -12.4), (-13.8, 3.0), (-21.1, 3.0)], 4.3, 9.0, 260.5),
        lean(w, [(-13.8, -12.4), (-9.6, -12.4), (-9.6, 2.0), (-13.8, 2.0)], 6.0, 9.0, 80.5),
        # the gate: two piers, the storeys over the arch, the lower bay beside it
        P(w.box(-17.8, -9.6, -17.5, -16.4), 0, 4.2),
        P(w.box(-17.8, -9.6, -13.5, -12.4), 0, 4.2),
        roof(w, -17.8, -9.6, -17.5, -12.4, 10.2, 12.8, 'gabled', 350.5, 4.2),
        lean(w, [(-17.7, -21.9), (-9.6, -21.9), (-9.6, -17.5), (-17.7, -17.5)], 8.4, 10.0, 350.5),
        roof(w, -17.7, -10.5, -32.0, -21.9, 6.0, 7.9, 'gabled', 80.5),
        roof(w, -20.3, -10.5, -41.6, -31.9, 7.1, 11.8, 'hipped'),
        # the old tower and its wing
        roof(w, -15.6, -6.7, -50.5, -41.6, 16.7, 21.3, 'pyramidal'),
        roof(w, -13.8, -8.5, -48.7, -43.4, 18.5, 25.1, 'pyramidal', None, 17),
        P(w.box(-12.4, -9.9, -47.3, -44.8), 20, 23.5),
        roof(w, -12.7, -9.6, -47.6, -44.5, 23.5, 25.3, 'pyramidal', None, 23.4),
        roof(w, -6.7, 14.9, -50.3, -40.6, 7.3, 14.0, 'gabled'),
    ]
    o = [s.ring([(1.2, 9.3), (-12.9, 2.9), (-14.5, 6.2), (-23.3, 2.2), (-19.7, -5.7), (-20.4, -6.0), (-14.0, -20.0), (-11.0, -18.6), (-2.9, -36.4),
                 (-5.2, -37.4), (-1.1, -46.6), (3.2, -44.6), (6.8, -52.4), (34.4, -39.3), (30.3, -30.4), (7.5, -41.8), (-.5, -24.3), (.3, -23.9),
                 (-7.1, -7.7), (4.6, -2.4), (27.0, -9.8), (27.0, -11.8), (30.9, -11.9), (30.8, -15.9), (44.2, -16.1), (44.2, -12.1), (74.6, -12.6),
                 (74.6, -16.5), (88.2, -16.7), (88.5, -.1), (74.6, .2), (74.6, -1.9), (58.1, -1.9), (58.0, -.2), (56.6, 1.9), (54.1, 2.4), (52.1, .7),
                 (51.8, -1.9), (44.4, -1.9), (44.4, .3), (28.1, .8), (28.1, 18.6), (14.4, 19.0), (14.2, 8.9), (13.0, 6.1), (8.4, 7.3)])]
    mark = ['.#.......#.',
            '.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': o, 'p': p, 'v': 160, 'g': mark}
