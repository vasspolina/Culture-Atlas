"""Old Orangery (Stara Oranzeria), Royal Lazienki, Warsaw: a long arcaded gallery on a terrace over its garden, with two wings running back
round a court; the wider eastern wing holds the Royal Theatre.

Measured: every eaves and ridge height and the terrace, from the state's lidar surface (Geoportal, 0.5 m), counted from the garden before
the front: eaves 10.9 m, ridges 15.7, terrace 1.6. On the theatre's side the ground lies about 3 m lower.
Plan: OpenStreetMap's outline (way 25748410), which agrees with the lidar.
Left out: dormers, chimneys, pilasters, the terrace's railing, the fence of the court.

`along` runs east along the front, `out` south to the garden; 0, 0 is 52.216492, 21.029972.
"""
from math import atan2, degrees, hypot

B = 90.7


def draw(h):
    s = h.site(B, 52.216492, 21.029972)
    P = h.part
    p = []

    def plane(pts, a, b, z, slope):
        """A roof slope over pts: height z on the line a-b, falling by `slope` a metre away from it (rising, if below 0)."""
        d = hypot(b[0] - a[0], b[1] - a[1])
        n = (-(b[1] - a[1]) / d, (b[0] - a[0]) / d)
        t = [(x - a[0]) * n[0] + (y - a[1]) * n[1] for x, y in pts]
        if (sum(t) < 0) == (slope > 0):     # n points down the slope
            n, t = (-n[0], -n[1]), [-x for x in t]
        slope = abs(slope)
        hi, lo = z - slope * min(t), z - slope * max(t)
        q = P(s.ring(pts), 0, round(hi, 2), round(hi - lo, 2), 'skillion')
        q[5] = round((B + degrees(atan2(n[1], n[0]))) % 360, 1)
        p.append(q)

    E, R = 10.9, 15.7
    W0, W1, T0, T1, N, C, S = -32.4, -18.5, 18.0, 44.3, -25.7, 1.9, 13.7

    # the long gallery, hipped at both ends
    m, a, b = (C + S) / 2 + .3, W0 + 6.0, T1 - 6.0
    plane([(W0, S), (T1, S), (b, m), (a, m)], (a, m), (b, m), R, (R - E) / (S - m))
    plane([(W0, C), (T1, C), (b, m), (a, m)], (a, m), (b, m), R, (R - E) / (m - C))
    plane([(W0, C), (a, m), (W0, S)], (W0, C), (W0, S), E, -(R - E) / 6)
    plane([(T1, C), (b, m), (T1, S)], (T1, C), (T1, S), E, -(R - E) / 6)

    # the two wings behind it, hipped at the back
    for a0, a1 in ((W0, W1), (T0, T1)):
        c, k = (a0 + a1) / 2, N + 5.3
        plane([(a0, N), (c, k), (c, m), (a0, m)], (c, k), (c, m), R, (R - E) / (c - a0))
        plane([(a1, N), (c, k), (c, m), (a1, m)], (c, k), (c, m), R, (R - E) / (c - a0))
        plane([(a0, N), (a1, N), (c, k)], (a0, N), (a1, N), E, -(R - E) / 5.3)

    # the terrace and its steps
    p.append(P(s.box(W0, T1, S, 20.4), 0, 1.6))
    p.append(P(s.box(1.6, 9.6, 20.4, 22.0), 0, 1.05))
    p.append(P(s.box(1.6, 9.6, 22.0, 23.6), 0, .5))
    return {'o': [s.ring([(W0, N), (W1, N), (W1, C), (T0, C), (T0, N), (T1, N), (T1, 20.4), (W0, 20.4)])], 'p': p, 'v': 341,
            'g': ['.#########.',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
