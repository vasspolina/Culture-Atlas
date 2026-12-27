"""Museum Schloss Bruck, Lienz: a castle on a wooded rise over the town, a tall square keep at the end of a ring of wings.

The wings stand round a narrow court behind one continuous battlemented wall; their roofs slope inwards, so that from the
town only the battlements show. The keep has a low pyramid roof. A stepped gatehouse, a low outer ward with two small round
towers at the foot of the keep, and a low range on the hill side complete it.

Measured: plan and heights from the Austrian state lidar surface and terrain models (BEV, 1 m), set against OpenStreetMap
and Esri's aerial picture; 0 here is 724 m above the sea, the ground at the gate. The keep's apex is 39 m up, the walls 17
to 21 m. OpenStreetMap maps the keep about 5 m too far to the south-west, so its place is taken from the lidar.
Seen in photographs: the town side, the gate, the keep from below, the far side through trees (Flickr).
Estimated: the size and number of the battlements, the steps of the gatehouse, the eaves of the keep's roof. The rise the
castle stands on, the stepped way up to the gate and the restaurant terrace are left out.

`along` runs north-east with the long side of the court; `out` runs south-east, towards the town.
"""
import math


def draw(h):
    s = h.site(40, 46.83228, 12.74915)
    part = h.part
    slope = lambda ring, lo, hi, down: [[s.ring(ring)], lo, hi, round(hi - lo, 1), 'skillion', down, 0]
    hill = [(-16, -19.5), (-10, -22.3), (17, -22), (15.5, -14), (-9, -13.5), (-15.9, -13), (-16.6, -16)]
    end = [(17, -22), (29, -17), (29.5, 4), (15.3, 5.8), (15.5, -14)]
    town = [(15.4, -3.6), (15.3, 5.8), (0, 8), (-12, 5.5), (-19, 2.5), (-14.5, -1), (-9, -3.6)]
    p = [part(s.ring(hill), 0, 14), slope(hill, 14, 16.8, 130),
         part(s.ring(end), 0, 17), slope(end, 17, 20, 220),
         part(s.ring(town), 0, 19), slope(town, 19, 20.8, 310)]
    # The keep and its roof.
    keep = [(-28.5, -12), (-16.5, -15.5), (-13.5, -1.5), (-25.5, 1.2)]
    over = [(-29.1, -12.4), (-16.2, -16.1), (-12.9, -1.1), (-25.9, 1.8)]
    p += [part(s.ring(keep), 0, 35.2), part(s.ring(over), 35.2, 39.0, 3.8, 'pyramidal')]
    # The outer wall of the ring with its battlements: each stretch, and the height of its top.
    for (a0, o0), (a1, o1), z in (((-16, -19.5), (-10, -22.3), 17.2), ((-10, -22.3), (17, -22), 17.2), ((17, -22), (29, -17), 19.6),
                                  ((29, -17), (29.5, 4), 20.6), ((29.5, 4), (0, 8), 21.2), ((0, 8), (-12, 5.5), 21.2), ((-12, 5.5), (-19, 2.5), 21.2)):
        n = math.hypot(a1 - a0, o1 - o0)
        u, w = ((a1 - a0) / n, (o1 - o0) / n), (-(o1 - o0) / n, (a1 - a0) / n)     # along the wall, and inwards
        def strip(t0, t1):
            q = [(a0 + u[0] * t + w[0] * d, o0 + u[1] * t + w[1] * d) for t, d in ((t0, 0), (t1, 0), (t1, 0.8), (t0, 0.8))]
            return s.ring(q)
        p.append(part(strip(0, n), 0, z))
        k = max(2, round(n / 3.4))
        for i in range(k):
            m = (i + 0.5) * n / k
            p.append(part(strip(m - 0.9, m + 0.9), z, round(z + 1.3, 1)))
    # The gatehouse: a block before the wall, its top stepping up to the middle.
    p += [part(s.ring([(-1.6, 7.0), (5.4, 6.4), (5.7, 9.6), (-1.3, 10.2)]), 0, 14.6),
          part(s.ring([(-0.1, 9.4), (4.2, 9.0), (4.3, 9.7), (0.0, 10.1)]), 14.6, 15.8),
          part(s.ring([(1.2, 9.3), (3.0, 9.1), (3.1, 9.8), (1.3, 10.0)]), 15.8, 17.0)]
    # The outer ward round the foot of the keep: a lean-to range, its two round towers, the wall on to the gate.
    ward = [(-36, -13), (-29, -15.5), (-25.5, 1.2), (-26, 3.5), (-30.5, 4)]
    p += [part(s.ring(ward), 0, 6.0), slope(ward, 6.0, 9.0, 235)]
    for a, o, r, z in ((-25.2, 4.3, 2.8, 8.6), (-35.2, -12.6, 2.2, 7.0)):
        p += [part(s.circle(a, o, r, 16), 0, z), part(s.circle(a, o, r + 0.4, 16), z, z + 2.0, 2.0, 'cone')]
    p.append(part(s.ring([(-23.5, 6.2), (-1.5, 9.8), (-1.5, 9.0), (-23.5, 5.4)]), 0, 5.2))
    # The low range on the hill side, its roof falling away from the wall.
    low = [(-9, -33.2), (10.6, -33.6), (10.8, -22.1), (-9.5, -22.4)]
    p += [part(s.ring(low), 0, 3.6), slope(low, 3.6, 6.6, 310)]
    ring = s.ring([(-37.3, -13.5), (-28.5, -15.6), (-16, -19.5), (-9.5, -22.4), (-9, -33.2), (10.6, -33.6), (10.8, -22.1), (17, -22), (29, -17),
                   (29.5, 4), (5.4, 7.3), (5.7, 9.6), (-1.3, 10.2), (-23.5, 6.8), (-27.5, 6.3), (-30.5, 4)])
    # Its mark: the keep under its low roof at one end, the battlemented wall running from it, the gate.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '#####......',
            '#####......',
            '#####.#.#.#',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#####.#####',
            '#####.#####']
    # From the town, below to the south-east.
    return {'o': [ring], 'p': p, 'v': 318, 'g': mark}
