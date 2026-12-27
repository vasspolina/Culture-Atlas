"""Casa Museu Ema Klabin, Rua Portugal 43, São Paulo (Alfredo Ernesto Becker, 1950s; built for Ema Klabin after Sanssouci
in Potsdam, according to the museum and the São Paulo press).

A flat-roofed house on one floor, bent round its garden: a crescent of round-arched windows between two wings with
rounded ends. From photographs of the garden side (the museum's site, Catraca Livre, São Paulo Secreto), Burle Marx's
1956 bird's-eye drawing of the house and garden on the museum's site, and a satellite picture.

Measured: the whole plan with its curves, and the height of 6 m, from OpenStreetMap's city survey. Estimated from the
photographs: the cornice line (5.4 m), the parapet set back behind it, the taller drum that ends the eastern wing, the
terrace steps. The round skylight is placed from the satellite picture. The street side is hidden in trees and in no
photograph seen: it is drawn plain.

Coordinates below are metres east and north of the point given to h.site.
"""
import math


def draw(h):
    s = h.site(0, -23.57361111, -46.67555556)
    part = h.part

    def en(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    def circle(e, n, r, k=32):
        return en([(e + r * math.cos(2 * math.pi * i / k), n + r * math.sin(2 * math.pi * i / k)) for i in range(k)])

    # The surveyed plan, anticlockwise from the west wing's end: the crescent, the east drum, the back.
    west = [(-36.7, 21.6), (-35.7, 21.6), (-34.4, 21.0), (-33.6, 19.8), (-33.6, 18.3)]
    crescent = [(-33.1, 16.2), (-32.2, 14.2), (-30.9, 12.3), (-29.3, 10.8), (-27.4, 9.6), (-25.3, 8.8), (-23.1, 8.4),
                (-20.8, 8.6), (-18.7, 9.1), (-16.7, 10.1), (-14.9, 11.5), (-13.4, 13.2)]
    east = [(-12.9, 14.6), (-12.2, 15.9), (-11.0, 16.8), (-9.6, 17.2), (-8.1, 17.1), (-7.2, 16.6)]
    back = [(3.3, 2.0), (-16.1, -13.6), (-21.5, -7.4), (-24.0, -9.7), (-43.4, 15.9)]
    plan = west + crescent + east + back

    def inset(pts, d):
        out, k = [], len(pts)
        for i in range(k):
            a, b, c = pts[i - 1], pts[i], pts[(i + 1) % k]
            u, v = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
            lu, lv = math.hypot(*u), math.hypot(*v)
            n1, n2 = (-u[1] / lu, u[0] / lu), (-v[1] / lv, v[0] / lv)
            q = 1 + n1[0] * n2[0] + n1[1] * n2[1]
            out.append((b[0] + d * (n1[0] + n2[0]) / q, b[1] + d * (n1[1] + n2[1]) / q))
        return out

    area = sum(plan[i - 1][0] * plan[i][1] - plan[i][0] * plan[i - 1][1] for i in range(len(plan)))
    way = 1 if area > 0 else -1       # which side of the outline is inside
    p = [part(en(inset(plan, 0.35 * way)), 0, 5.0),
         part(en(plan), 5.0, 5.4),                              # the cornice
         part(en(inset(plan, 1.0 * way)), 5.4, 6.0)]            # the parapet behind it
    # The drum at the end of the east wing, with its own cornice and attic.
    p.append(part(circle(-9.0, 13.1, 4.3), 0, 6.0))
    p.append(part(circle(-9.0, 13.1, 4.8), 6.0, 6.4))
    p.append(part(circle(-9.0, 13.1, 4.1), 6.4, 7.1))
    # The two steps of the terrace along the crescent.
    for r, z in ((9.6, 0.5), (9.0, 0.25)):
        t = [math.radians(195 + 135 * i / 18) for i in range(19)]
        p.append(part(en([(-22.6 + 11.2 * math.cos(x), 19.5 + 11.2 * math.sin(x)) for x in t] +
                         [(-22.6 + r * math.cos(x), 19.5 + r * math.sin(x)) for x in reversed(t)]), 0, z))
    # The round skylight over the hall.
    p.append(part(circle(-27.6, 0.3, 3.0, 24), 6.0, 6.7, 0.6, 'cone'))
    # Its mark: the house bent round the garden.
    mark = ['.##.....##.',
            '###.....###',
            '###.....###',
            '####...####',
            '###########',
            '###########',
            '.#########.',
            '..#######..']
    return {'o': [en(plan)], 'p': p, 'v': 158, 'g': mark}
