"""Pinacoteca Comunale, Palazzo Vitelli alla Cannoniera, Città di Castello (first half of the 16th century, for Alessandro Vitelli; given to the town by
Elia Volpi in 1912). The long garden front: a south bay that spans the street, the painted front in two heights, a wing with an open loggia of four
arches on its upper floor, and a lower wing to the north. The arcaded garden building on the south and the garden are left out.

Measured: the plan, from OpenStreetMap (way 133790421), checked against Esri's dated aerials (2021 to 2026); the street under the south bay is on the
same map. Worked out from photographs, two ways that agree within 0.5 m (the straight view scaled on the plan's length, and the camera of a view from
above): eaves of the front 12.7 and 13.3 m, loggia wing 12.6, floor band 7.9, lower wing 7.7, ridge 17.1. No open height data was reachable.
Estimated: eaves on the street behind, ridges of the loggia and lower wings, the low block round the light well, the depth of the loggia.

`along` runs north by the garden front (bearing 2.3), `out` east to the garden.
"""
import math


def draw(h):
    B = 2.3
    s = h.site(B, 43.45435, 12.23855)
    r, b, part = s.ring, s.box, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = part(r([p[:2] for p in pts]), round(lo, 2), round(hi, 2), round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    E, W0, W1, W2, W3 = 12.3, -9.1, -8.6, -8.4, -6.6     # garden wall; the street wall at -24, -19.6, -15.6 and 21.9
    SB, S, J, N, L, X = -24.0, -15.0, 7.0, 22.1, 42.3, 55.5
    e0, e1, e2, w, top, R = 13.1, 12.7, 13.3, 13.1, 17.1, 2.3
    # south bay over the street (an arch between -19.6 and -15.6), then the main house in two heights
    p = [part(r([(SB, W0), (-19.6, W1), (-19.6, E), (SB, 11.9)]), 0, e0),
         part(r([(-19.6, W1), (-15.6, W2), (-15.6, E), (-19.6, E)]), 6.2, e0),
         part(b(-19.6, -18.9, E - .8, E), 5.0, 6.2), part(b(-16.3, -15.6, E - .8, E), 5.0, 6.2),
         part(b(-15.6, S, W2, E), 0, e0), part(r([(S, W2), (J, -7.4), (J, E), (S, E)]), 0, e1),
         part(r([(J, -7.4), (N, W3), (N, E), (J, E)]), 0, w), part(b(J, N, 11.6, E), w, e2),
         part(r([(S, W2), (J, -7.4), (J, R), (S, R)]), e1, w)]
    # roofs: hipped to the south; the garden slope starts lower in the southern half and leaves a strip of wall at the ridge
    ov = .5
    sw, se, ne, nw, a, z = (SB - ov, W0 - ov, w), (SB - ov, E + ov, e0), (N, E + ov, e2), (N, W3 - ov, w), (-13.0, R, top), (N, R, top)
    p += [face(sw, se, a), face(se, (S, E + ov, e0), a), face(sw, a, nw), face(a, z, nw),
          face((S, E + ov, e1), (J, E + ov, e1), (J, R, 15.8), (S, R, 15.8)), part(b(-13.0, J, R - .3, R), 13.1, 17.0),
          face((J, E + ov, e2), ne, z, (J, R, top))]
    # loggia wing: solid to the band, four arches between slim columns above, a closed room at the north end
    f, t, q0, q1 = 7.9, 12.6, 23.2, 35.2
    p += [part(b(N, L, 2.7, E), 0, f), part(b(N, L, 2.7, 8.0), f, t), part(b(q1, L, 8.0, E), f, t), part(b(N, q0, 8.0, E), f, t),
          part(b(q0, q1, E - .6, E), 11.8, t)]
    m = (q1 - q0) / 4
    for i in range(4):
        x = q0 + m * i
        for g, lo in ((.25, f), (.5, 10.7), (.95, 11.3)):
            u, v = x + (g if i or g > .25 else 0), x + m - (g if i < 3 or g > .25 else 0)
            if u > x:
                p.append(part(b(x, u, E - .5, E), lo, 11.8))
            if v < x + m:
                p.append(part(b(v, x + m, E - .5, E), lo, 11.8))
    p += [face((N, E + ov, t), (L + .3, E + ov, t), (L + .3, 7.4, 14.3), (N, 7.4, 14.3)),
          face((N, 7.4, 14.3), (L + .3, 7.4, 14.3), (L + .3, 2.2, t), (N, 2.2, t))]
    # lower wing to the north, hipped at its end, and the low block between it, the light well and the street
    p += [part(b(L, X, 2.7, 11.9), 0, 7.7), part(r([(35.6, -6.3), (X, -5.0), (X, 2.7), (35.6, 2.7)]), 0, 7.2)]
    c, d = (L, 7.3, 9.8), (X - 4.6, 7.3, 9.8)
    p += [face((L, 12.4, 7.7), (X + ov, 12.4, 7.7), d, c), face((X + ov, 12.4, 7.7), (X + ov, 2.7, 7.7), d), face((X + ov, 2.7, 7.7), (L, 2.7, 7.7), c, d),
          face((35.6, 2.7, 8.8), (X, 2.7, 8.8), (X, -5.4, 7.2), (35.6, -5.4, 7.2))]
    mark = ['...........',
            '####.......',
            '###########',
            '###########',
            '####.#.#.##',
            '#.#..#.#.##',
            '###########',
            '#.#.#######',
            '###########',
            '#.#########',
            '#.#########']
    o = [(SB, W0), (N, W3), (22.5, 2.7), (35.6, 2.7), (35.6, -6.3), (X, -5.0), (X, 11.9), (L, 11.9), (L, E), (SB, 11.9)]
    # From above the garden, looking south-west along the front.
    return {'o': [r(o)], 'p': p, 'v': 250, 'g': mark}
