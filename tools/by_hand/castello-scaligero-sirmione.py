"""Castello Scaligero, Piazza Castello 34, Sirmione: the moated castle of the Della Scala, standing in Lake Garda. Three corner towers and the keep joined
by walls round a court with one roofed wing; a gate in front of the west door; a lower ward to the south with its own gate tower; and to the east the
walled dock, with a roofed tower at one corner and an open one at the other.

Measured, from Lombardy's open town map (building volumes, heights above ground): the plans of the castle towers, gates, wing and roofed dock tower; corner towers
19 m to the tips of the battlements, keep 30, gate at the west door 10.9 (the map says 30.9, which every photograph contradicts), roofed dock tower 12.4.
Read from photographs through a camera fitted to those towers, good to about 1 m: castle walls 13.7, south gate tower 13 and small tower 9.8 (the map's 8.4 and 6.1
are below the battlements), walls of the lower ward and dock about 5. The dock's open tower, 7.7, is scaled from one photograph. The walls' lines come
from the 2021 aerial, with the lean of the taller ones taken off.
Estimated: the slope of the wing's roof, the little roof on the keep, the inner gate of the lower ward, the paved ledge along the dock and the outwork on the
shore. Battlements are spaced evenly, fewer than there are; those of the low walls are left out. Heights count from the quay, about 2 m above the lake.
Left out: the drawbridges and the town's own gate across the moat.

`along` runs east, `out` south.
"""
import math


def draw(h):
    s = h.site(90, 45.49232, 10.60888)
    r, b, part = s.ring, s.box, h.part
    M = 1.7                                       # height of a battlement
    p = []

    def strip(a, c, t):
        """A wall's plan: from a to c, thickness t, half to each side."""
        d = math.hypot(c[0] - a[0], c[1] - a[1])
        x, y = -(c[1] - a[1]) / d * t / 2, (c[0] - a[0]) / d * t / 2
        return r([(a[0] + x, a[1] + y), (c[0] + x, c[1] + y), (c[0] - x, c[1] - y), (a[0] - x, a[1] - y)])

    def teeth(a, c, top, n, skip=0, w=1.4, t=.6):
        """n battlements evenly from a to c; skip=1 leaves out the last."""
        d = math.hypot(c[0] - a[0], c[1] - a[1])
        u = ((c[0] - a[0]) / d, (c[1] - a[1]) / d)
        for i in range(n - skip):
            m = w / 2 + (d - w) * i / (n - 1)
            q = [(a[0] + u[0] * (m + e), a[1] + u[1] * (m + e)) for e in (-w / 2, w / 2)]
            p.append(part(strip(q[0], q[1], t), top - M, top))

    def tower(ring, top, corners, n=3):
        p.append(part(r(ring), 0, top - M))
        cx, cy = sum(x for x, y in corners) / len(corners), sum(y for x, y in corners) / len(corners)
        c = [(x + (cx - x) * .09, y + (cy - y) * .09) for x, y in corners]
        for i in range(len(c)):
            teeth(c[i], c[(i + 1) % len(c)], top, n, 1)

    # castle walls
    W = 13.7
    for a, c, t, n in (((-45.6, -8.9), (-25.4, -16.4), 1.6, 7), ((-46.8, .8), (-41.4, 12), 1.8, 4), ((-37, 13), (-17, 1), 2.2, 7), ((-17.6, -13.6), (-14.9, -.6), 1.6, 4)):
        p.append(part(strip(a, c, t), 0, W - M))
        d = math.hypot(c[0] - a[0], c[1] - a[1])
        x, y = (c[1] - a[1]) / d * (t / 2 - .3), -(c[0] - a[0]) / d * (t / 2 - .3)     # on the outer edge
        if a[1] > 0 or c[1] > a[1] + 10:
            x, y = -x, -y
        if n == 4 and a[0] > -20:
            x, y = -x, -y
        teeth((a[0] + x, a[1] + y), (c[0] + x, c[1] + y), W, n)
    # wing along the north wall, its roof falling to the court
    q = part(r([(-46, -8.2), (-25.4, -15.8), (-17.6, -13.6), (-16, -10.2), (-25.5, -7.3), (-40.4, -1.4), (-46.4, -.6)]), 0, 11.8, 2.4, 'skillion')
    q[5] = 159
    p.append(q)
    # corner towers
    tower([(-52.8, -7.7), (-47, -10.5), (-45.2, -7), (-47.3, -6), (-46.4, -3.4), (-50.2, -2)], 19.3, [(-52.8, -7.7), (-46.4, -10.7), (-44.4, -5), (-50.2, -2)])
    tower([(-20.3, -20.2), (-26.4, -17.7), (-24.8, -14.3), (-22.5, -15), (-21.3, -12.4), (-17.8, -14.1)], 18.9, [(-20.3, -20.2), (-26.4, -17.7), (-23.8, -11.6), (-17.8, -14.1)])
    tower([(-37.4, 12.3), (-39.4, 13.1), (-40.4, 11.3), (-44.1, 13), (-41.4, 18.7), (-35.5, 16)], 19.1, [(-38.2, 10.3), (-44.1, 13), (-41.4, 18.7), (-35.5, 16)])
    # keep: shaft, wider head on its corbels, small roof
    keep = [(-19, -8.2), (-26.1, -5.3), (-22.8, 2.5), (-15.7, -.4)]
    kx, ky = -20.9, -2.85
    head = [(kx + (x - kx) * 1.13, ky + (y - ky) * 1.13) for x, y in keep]
    p.append(part(r(keep), 0, 25.6))
    tower(head, 30, head, 4)
    p[-13][1] = 25.6
    p.append(part(s.circle(kx, ky, 2.4, 6), 28.3, 31.9, 1.1, 'pyramidal'))
    # gate before the west door
    gate = [(-48, -2.6), (-54.4, -1.3), (-51.7, 4.2), (-45.9, 1.7)]
    tower(gate, 10.9, gate)
    # lower ward: small tower, gate tower, walls, inner gate
    tower([(-30.9, 21.5), (-35.9, 24), (-34.1, 27.7), (-29.1, 25.4)], 9.8, [(-30.9, 21.5), (-35.9, 24), (-34.1, 27.7), (-29.1, 25.4)])
    tower([(-14.2, 20.8), (-22.3, 21.3), (-21.5, 27.7), (-13.7, 27.1)], 13, [(-14.2, 20.8), (-22.3, 21.3), (-21.5, 27.7), (-13.7, 27.1)])
    for a, c, t, z in (((-39.6, 17.6), (-35, 24.4), 1, 5), ((-30, 23.6), (-22, 22), 1, 6.5), ((-26.6, 7.6), (-24.4, 21.5), .9, 8.5), ((-20.4, 4), (-16.2, 21), .9, 8.5), ((-26, 11), (-18.7, 9.2), 1.6, 9.5)):
        p.append(part(strip(a, c, t), 0, z))
    # ward between castle and dock: its wall, and the ledge along the water
    p += [part(strip((-12.4, -14), (-8.8, 17.4), 1), 0, 5),
          part(r([(-11.8, -14.5), (-8.6, -14.5), (-5.2, 17.6), (-8.2, 17.6)]), 0, 1),
          part(r([(-14, 17), (-5.2, 17.6), (-6, 22.6), (-9, 22)]), 0, 5)]
    # dock
    p += [part(strip((-19, -17.4), (-8.4, -17), 1.6), 0, 5), part(b(-11.5, -8.2, -18, -13.6), 0, 5),
          part(strip((-8.4, -17), (36.8, -15.6), 1.8), 0, 5), part(b(10.5, 15, -17.6, -14.6), 0, 6.8),
          part(r([(36.7, -18.2), (36.5, -13.5), (39.1, -13), (40.3, -10.4), (44.9, -10.8), (44.3, -18.2)]), 0, 11),
          part(r([(36, -18.9), (35.9, -13.2), (38.6, -12.4), (39.9, -9.8), (45.5, -10.2), (44.9, -18.9)]), 11, 12.4, 1.4, 'pyramidal'),
          part(strip((41.2, -10.5), (45.2, 24.4), 1.5), 0, 5),
          part(strip((-14, 23.2), (43, 36.4), 1.8), 0, 5), part(r([(15.6, 27.6), (20.8, 28.6), (20.2, 32), (14.8, 30.7)]), 0, 6.8),
          part(r([(43.4, 33), (50, 32.2), (51.2, 41), (41.2, 38.6)]), 0, 7.7)]
    # outwork on the shore before the south gate
    p += [part(b(-21.6, -14.8, 31.8, 47.4), 0, 1.4), part(b(-15.6, -14.6, 31.2, 47.8), 0, 5), part(b(-21.8, -21, 31.8, 40), 0, 5)]
    o = [(-52.8, -7.7), (-20.3, -20.2), (-18, -18.2), (36.6, -16.6), (36.7, -18.2), (44.3, -18.2), (44.9, -10.8), (42, -10.4), (46, 24.4), (44.4, 24.5), (40.4, -10.5), (39.1, -13), (36.5, -14.6),
         (-8.6, -14.5), (-5.2, 17.6), (-6, 24), (43.4, 35), (43.4, 33), (50, 32.2), (51.2, 41), (41.2, 38.6), (41.2, 36.8), (-14, 24.2), (-13.7, 27.1), (-21.5, 27.7), (-22.2, 22.6), (-29.6, 24), (-29.1, 25.4), (-34.1, 27.7),
         (-40, 18), (-41.4, 18.7), (-44.1, 13), (-42.4, 12), (-47.4, 2.4), (-51.7, 4.2), (-54.4, -1.3), (-50.6, -2.4)]
    return {'o': [r(o)], 'p': p, 'v': 28,
            'g': ['.....#.#...',
                  '.....###...',
                  '.....###...',
                  '.....###...',
                  '#.#..###.#.',
                  '###..###.#.',
                  '###########',
                  '#.#######.#',
                  '###########',
                  '####...####',
                  '####...####']}
