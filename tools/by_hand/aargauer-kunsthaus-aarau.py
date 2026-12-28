"""Aargauer Kunsthaus, Aarau: the tall stone hall of 1959 with its glass gable roof (Loepfe, Hänni and Hänggli), and the low glazed wing of
2003 by Herzog & de Meuron beside it, under a moss-covered roof whose edges fold down to the square and the street.

Measured: plan and all roof heights, from swisstopo's lidar surface (2020) less its terrain model, above the paving at the entrance corner
(387.8 m above sea): hall walls 13.1 m, glass ridge 17.1; low roof 4.8 m along its folded edges, up to 7.0 behind the entrance corner
and 5.5 to 5.8 at the back and beside the hall; open court at street level. OpenStreetMap's outline agrees with the lidar and aerial.
Estimated: nothing of the massing; the roof planes are fitted to the lidar within about 0.3 m. Left out: the round stair opening in the
low roof, balustrades, the path that runs on south, and the block with round rooflights behind, which the federal register lists as
a separate building shared with the cantonal library.

`along` runs west-south-west (bearing 252.7), `out` north-north-west, towards the street.
"""
import math

B = 252.7


def draw(h):
    s = h.site(B, 47.3901, 8.04455)
    p = []

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def cut(r, i, sign, lim):
        """The part of the convex ring `r` where sign * coordinate i <= sign * lim."""
        out = []
        for k, u in enumerate(r):
            w = r[(k + 1) % len(r)]
            du, dw = sign * (u[i] - lim), sign * (w[i] - lim)
            if du <= 0:
                out.append(u)
            if du * dw < 0:
                t = du / (du - dw)
                out.append((u[0] + (w[0] - u[0]) * t, u[1] + (w[1] - u[1]) * t))
        return out

    def plane(ring, tri, base):
        """A sloping roof over `ring`, lying in the plane through three points (along, out, height)."""
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = tri
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        gx = ((z1 - z0) * (y2 - y0) - (z2 - z0) * (y1 - y0)) / d
        gy = ((x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0)) / d
        z = [z0 + gx * (a - x0) + gy * (o - y0) for a, o in ring]
        q = h.part(s.ring(ring), base, round(max(z), 2), round(max(z) - min(z), 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        p.append(q)

    # the hall
    p.append(h.part(s.ring(box(-7.4, 10.4, -37.3, 11.6)), 0, 13))
    for a0, a1, z0, z1 in ((-7, 1.5, 13, 17.1), (1.5, 10, 17.1, 13)):
        plane(box(a0, a1, -37, 11.4), ((a0, 0, z0), (a1, 0, z1), (a0, 5, z0)), 13)
    # the low wing: walls round the court
    for r in (box(-32.4, -7.4, -11.3, 11.4), box(-32.4, -14.4, -24.2, -11.3), box(-32.4, -7.4, -37.3, -24.2)):
        p.append(h.part(s.ring(r), 0, 4.8))
    # folded edges to the square and the street
    e, n, w, sw, se = (-32.4, 11.4), (-29.5, 9), (-7.4, 10.3), (-7.4, -37.3), (-31, -37.3)
    plane([e, n, se, (-32.4, -37.3)], (e + (4.8,), (-32.4, 0, 4.8), n + (7,)), 4.8)
    plane([e, (-7.4, 11.4), w, n], (e + (4.8,), (-7.4, 11.4, 4.8), n + (7,)), 4.8)
    # the roof behind them, in two planes, less the court
    for t in ((n + (7,), w + (5.75,), sw + (5.6,)), (n + (7,), sw + (5.6,), se + (5.55,))):
        r = [c[:2] for c in t]
        mid = cut(cut(r, 1, -1, -24.2), 1, 1, -11.3)
        for q in (cut(r, 1, -1, -11.3), cut(r, 1, 1, -24.2), cut(mid, 0, 1, -14.4)):
            if len(q) > 2:
                plane(q, t, 4.8)
    return {'o': [s.ring([e, (-7.4, 11.4), (-7.4, 11.6), (10.4, 11.6), (10.4, -37.3), (-32.4, -37.3)])], 'p': p, 'v': 208,
            'g': ['........#..',
                  '......#####',
                  '....#######',
                  '....#######',
                  '....#######',
                  '.##########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
