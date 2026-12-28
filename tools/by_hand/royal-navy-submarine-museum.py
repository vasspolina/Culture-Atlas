"""Royal Navy Submarine Museum, Haslar Jetty Road, Gosport: the submarine HMS Alliance standing on supports in a dock of its own at the
water's edge, and three museum buildings on the quay beside it.

The largest (the visitor centre, called the John Fieldhouse Building in the museum's tenders) is a grey metal hump with a half-round end
towards the harbour, bulging over a recessed base, with a drum on top like a submarine's fin; a white flat-roofed block stands behind it.
Behind that is a long gallery whose metal roof bends down towards both ends and slopes to one side, and between it and the submarine is
the older low building that carried the "Submarine Museum" sign. HMS Alliance is drawn because visitors go through it and it has stood
here, out of the water, as part of the museum.

Sources: photographs from the harbour, the quay, the marina and the air (stock, press, tourism pages), Esri aerial, Environment Agency 1 m
lidar, OpenStreetMap's outlines. Measured in the lidar, above the quay: hump 7.9 m, its drum 11.8, white block 7.2, long gallery 3.4 at the
ends to 7.2 in the middle, old building 3 to 4.3. Measured above the submarine's own dock floor, which is 1.2 m lower: casing 7.1, fin 13.6,
bow about 8.9; its length (83 m) and place too. Estimated: the curve of the hull below its widest line, its supports, the recess under
the hump. Left out: periscopes and masts, planes and propellers, gangways, the bridge, sheds and exhibits on the quay.

Frame: h.site(48) at 50.788, -1.1198: `along` runs north-east to the harbour, `out` south-east, in metres.
"""
import math


def draw(h):
    s = h.site(48, 50.788, -1.1198)
    P, b, r = h.part, s.box, s.ring

    def hump(R, a0=23.5):                                 # square behind, half round to the harbour
        t = [math.radians(-90 + 180 * i / 20) for i in range(21)]
        return r([(a0, -1.7 - R)] + [(37.3 + R * math.cos(x), -1.7 + R * math.sin(x)) for x in t] + [(a0, -1.7 + R)])

    def oval(a, o, ra, ro, n=20):
        return r([(a + ra * math.cos(2 * math.pi * i / n), o + ro * math.sin(2 * math.pi * i / n)) for i in range(n)])

    p = [P(hump(11.2), 0, 1.3), P(hump(12.4), 1.3, 4), P(hump(11.8), 4, 5.4), P(hump(10.8), 5.4, 6.5), P(hump(9.4), 6.5, 7.3), P(hump(7.6), 7.3, 7.9),
         P(oval(34.4, -2.2, 2.9, 2.5), 7.9, 9.8), P(oval(34.4, -2.2, 2.6, 2.2), 9.8, 11.8),
         P(b(9.5, 27, -14.4, -2.8), 0, 7.2), P(b(14, 24, -2.8, 1.6), 0, 3.6)]
    # the long gallery: ten slices of a roof that is highest in the middle and slopes down to the south-east
    for i in range(10):
        a0 = -34.6 + 4.22 * i
        q = ((a0 + 2.11 + 13.5) / 21.1) ** 2
        lo, hi = 6.0 - 2.7 * q, 7.2 - 3.6 * q
        p.append(P(b(a0, a0 + 4.22, -15, -6.7), 0, round(hi, 2), round(max(.2, hi - lo), 2), 'skillion'))
        p[-1][5] = 138
    # the older low building
    p += [P(b(-39, -31.4, -28.6, -20.8), 0, 4.3, 1.3, 'gabled'), P(b(-31.4, -20.6, -28.2, -21), 0, 3.4), P(b(-20.6, 2, -27.6, -21), 0, 3)]
    # HMS Alliance, in level slices. Stations: along, half width, keel, widest line, top of the round hull
    c = -35.6
    st = [(-5, .3, 3.6, 4.8, 6), (0, 1, 3, 4.4, 6), (8, 2, 1.8, 3.8, 6), (16, 2.8, 1.1, 3.4, 6.1), (24, 3.4, .8, 3.2, 6.2), (52, 3.4, .8, 3.2, 6.2), (60, 2.9, 1.2, 3.8, 6.4),
          (66, 2.3, 2, 4.6, 7), (71, 1.7, 3.2, 5.8, 7.8), (75, 1.1, 4.8, 7, 8.3), (78.6, .3, 7, 7.8, 8.6)]

    def level(z0, z1):
        z, side = (z0 + z1) / 2, []
        for i in range(43):
            a = -5 + 83.6 * i / 42
            u, v = next((u, v) for u, v in zip(st, st[1:]) if a <= v[0] + 1e-6)
            f = (a - u[0]) / (v[0] - u[0])
            w, k, m, t = (u[j] + (v[j] - u[j]) * f for j in (1, 2, 3, 4))
            e = (z - m) / ((t - m) if z > m else (m - k))
            if abs(e) < 1: side.append((a, w * math.sqrt(1 - e * e)))
        return r([(a, c - w) for a, w in side] + [(a, c + w) for a, w in reversed(side)])

    z = [.8, 1.3, 2, 2.8, 4, 4.9, 5.6, 6.2, 6.9, 7.6, 8.2]
    p += [P(level(z0, z1), z0, z1) for z0, z1 in zip(z, z[1:])]
    p.append(P(b(-5, 64, c - 1.1, c + 1.1), 5.6, 7.1))
    p += [P(b(64, 70, c - 1.1, c + 1.1), 6.2, 7.5), P(oval(72.8, c, 3.4, 1.2), 7.2, 8.9),
          P(oval(34.3, c, 3, 1.1), 7.1, 13.6), P(b(35.5, 43, c - .9, c + .9), 7.1, 11.3)]
    p += [P(b(a - .8, a + .8, c - 1.8, c + 1.8), 0, z) for a, z in ((10, 2.2), (24, 1), (38, 1), (52, 1), (62, 1.5))]
    o = [r([(-5, c - .8), (12, c - 2.7), (20, c - 3.4), (56, c - 3.4), (70, c - 2.2), (78.6, c), (70, c + 2.2), (56, c + 3.4), (20, c + 3.4), (12, c + 2.7), (-5, c + .8)]),
         b(-39, 2, -28.6, -20.8), b(-34.6, 7.6, -15, -6.7),
         r([(9.5, -14.4), (37, -14.1), (43.5, -12.4), (48, -7.9), (49.7, -1.7), (48, 4.5), (43.5, 9), (37, 10.7), (23.5, 10.7), (23.5, 1.6), (14, 1.6), (14, -2.8), (9.5, -2.8)])]
    return {'o': o, 'p': p, 'v': 255, 'g': [
        '......#....',
        '......#....',
        '.....##....',
        '.....##..##',
        '..#########',
        '#########.#',
        '.########..',
        '...#..#....']}
