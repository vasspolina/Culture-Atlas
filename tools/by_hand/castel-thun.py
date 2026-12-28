"""Castel Thun, above Vigo di Ton in the Val di Non: the palace of the Thun family, four wings round a court with a pointed turret on three
sides, raised on a walled terrace; the Loggiato dei Cannoni across its north end, between two battlemented towers; the dry moat with its bridge;
the outer front with the gate and a roofed tower at each end; and to the south two broad roofed towers over the garden, the tower of the library
and the tower of Basilio.

Measured, from the province of Trento's open lidar (surface and ground, half-metre grid, 2014 to 2018): every plan and height here. Heights count from
the road before the outer gate, 599.5 m above sea: the terrace is 6.1 above it, the palace's eaves 25.3 and ridges 29.2, the turrets 30.5 to 31, the outer
towers 12. Checked against the province's aerial of 2015, OpenStreetMap's outlines (good to about 1 m) and photographs of the entrance, the garden side
and from the air. Plans run to the eaves, so the walls stand up to about half a metre proud of the real ones.
Estimated: the thickness of the bridge, the number of battlements on the two towers. The moat lies 2.5 below the road and is not shown.
Left out: the lower garden, the tournament field with its boundary walls and round bastions, the chimneys.

`along` runs north, `out` east.
"""
import math


def draw(h):
    B = 0
    s = h.site(B, 46.273403, 11.09037)
    r, b, P = s.ring, s.box, h.part
    p = []

    def lean(quad, base, eave, top):
        """One slope of a roof: quad's first side is the eaves, its third the ridge."""
        (a0, o0), (a1, o1) = quad[0], quad[1]
        na, no = o1 - o0, a0 - a1
        ma, mo = (quad[2][0] + quad[3][0] - a0 - a1) / 2, (quad[2][1] + quad[3][1] - o0 - o1) / 2
        if na * ma + no * mo > 0:
            na, no = -na, -no
        q = P(r(quad), base, top, top - eave, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(no, na))) % 360, 1)
        p.append(q)

    # the terrace, with the parapets on its garden and east sides
    terrace = [(-39, -27.5), (-20, -29.8), (3, -33.4), (20, -34.6), (27.5, -27), (32, 15.5), (27, 26.4), (15.5, 28.4), (-24.9, 25.8), (-28, 20.1), (-35, 19.9), (-41, -21)]
    p += [P(r(terrace), 0, 6.1), P(r([(-41, -21), (-39.8, -21), (-34.4, 19.9), (-35.6, 19.9)]), 0, 8.2),
          P(r([(-24.9, 25.9), (15.5, 28.5), (26.8, 26.6), (26.6, 25.5), (15.5, 27.4), (-24.8, 24.8)]), 0, 8)]
    # the palace: outer eaves, ridge, eaves of the court
    E, R, I = 25.3, 29.2, 25.6
    tl, tr, br, bl = (-14.8, -14), (10, -17), (9.9, 8.3), (-10.6, 8.7)
    lean([(-19.6, -18), (14.6, -22.2), tr, tl], 6.1, E, R)
    lean([(14.6, -22.2), (17.6, -12), (10, -12), tr], 6.1, E, R)
    lean([(17.6, -12), (18.1, 14.4), br, (10, -12)], 6.1, E, R)
    lean([(18.1, 14.4), (-13, 14.2), bl, br], 6.1, E, R)
    lean([(-13, 14.2), (-19.2, -8), (-13.7, -8), bl], 6.1, E, R)
    lean([(-19.2, -8), (-19.6, -18), tl, (-13.7, -8)], 6.1, E, R)
    c = [(-8.4, -10.2), (3, -10.6), (3.4, 4), (-6.4, 5.2)]
    for i, (g, k) in enumerate(((tl, tr), (tr, br), (br, bl), (bl, tl))):
        lean([c[i], c[(i + 1) % 4], k, g], 6.1, I, R)
    p += [P(b(12.2, 17.4, 12, 18), 6.1, 26.8, 1.7, 'hipped'),
          P(b(-6.4, -.3, -24.6, -18.4), 6.1, 31, 2.8, 'pyramidal'), P(b(16.4, 21.4, -4, 2.2), 6.1, 30.5, 3.2, 'pyramidal'),
          P(r([(-22, -5.8), (-17.4, -6.6), (-16.2, .4), (-20.8, 1.2)]), 6.1, 31, 2.7, 'pyramidal')]
    # towers of the garden side, and the little one on the parapet
    lib = [(-51, -32.4), (-39.6, -32.9), (-38.4, -21.2), (-49.6, -20.9)]
    bas = [(-41, 20), (-28.4, 20.1), (-25, 23.4), (-25.6, 33.5), (-41, 33.4)]
    p += [P(r(lib), 0, 15.1, 2.5, 'pyramidal'), P(r(bas), 0, 17.4, 6.6, 'pyramidal'), P(b(-39.2, -31.6, -6.2, -.2), 0, 10.2, 1.1, 'hipped')]
    # Loggiato dei Cannoni with its end blocks and battlemented towers
    log = [(27.2, -27.5), (39.3, -27.5), (43.2, 14.6), (31.9, 15.6)]
    n_end, s_end = [(19.5, -33.4), (36.4, -32.6), (36.4, -26.2), (19.6, -26.2)], [(25.4, 18), (42, 14.8), (42, 21.7), (27, 26.3)]
    nt, st = [(36.2, -32.6), (43.8, -31.9), (43.3, -25.3), (36.5, -25)], [(41.8, 15.3), (48.7, 14.1), (49.4, 19.4), (42.4, 21.4)]
    p += [P(r(log), 0, 11.4, 1.9, 'gabled'), P(r(n_end), 0, 11.4, 1.8, 'gabled'), P(r(s_end), 0, 11.8, 2.2, 'gabled')]
    for t in (nt, st):
        p.append(P(r(t), 0, 13.3))
        ca, co = sum(x for x, y in t) / 4, sum(y for x, y in t) / 4
        q = [(x + (ca - x) * .1, y + (co - y) * .1) for x, y in t]
        for i in range(4):
            (a0, o0), (a1, o1) = q[i], q[(i + 1) % 4]
            for f in (0, 1 / 3, 2 / 3):
                a, o = a0 + (a1 - a0) * f, o0 + (o1 - o0) * f
                p.append(P(b(a - .6, a + .6, o - .6, o + .6), 13.3, 15))
    # the outer front: tower, wall, gate, wall, tower; the bridge and the walls across the moat's ends
    t1, gate, t2 = [(50.2, -38.6), (62.4, -38.6), (62.4, -26.5), (50.2, -26.5)], [(53.2, -10.5), (60.7, -11.7), (61.5, -4.2), (53.9, -3)], [(56.6, 12.4), (66.8, 10.3), (68.8, 20.8), (58.3, 22.5)]
    p += [P(r(t1), 0, 12.3, 2.6, 'pyramidal'), P(r(gate), 0, 9.9, 1.4, 'pyramidal'), P(r(t2), 0, 12.1, 2.4, 'pyramidal'),
          P(r([(55.2, -26.6), (57.3, -26.6), (58, -11), (56.1, -11)]), 0, 4.4), P(r([(57.3, -26.6), (58.2, -26.6), (58.9, -11), (58, -11)]), 0, 6.1),
          P(r([(57.6, -3.8), (59.9, -4), (61.2, 11.6), (59.2, 12)]), 0, 4.4), P(r([(59.9, -4), (60.9, -4), (62.2, 11.4), (61.2, 11.6)]), 0, 6.2),
          P(r([(41, -9), (53.3, -9.7), (53.6, -4.6), (41.4, -4.1)]), 1.9, 3.6),
          P(r([(43.6, -31.7), (50.4, -31.2), (50.4, -29.8), (43.6, -30.2)]), 0, 3.3), P(r([(49.1, 17), (57.4, 16), (57.6, 17.8), (49.3, 18.8)]), 0, 3.3)]
    return {'o': [r(q) for q in (terrace, lib, bas, log, n_end, s_end, nt, st, t1, gate, t2)], 'p': p, 'v': 205,
            'g': ['.....#.....',
                  '....###....',
                  '..#######..',
                  '..#.#.#.#..',
                  '..#######..',
                  '..#.#.#.#..',
                  '##.#####.##',
                  '##.......##',
                  '###########',
                  '##.##.##.##',
                  '#####.#####']}
