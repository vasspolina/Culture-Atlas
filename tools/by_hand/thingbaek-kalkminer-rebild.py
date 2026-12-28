"""Rebildcentret with Thingbaek Kalkminer, Skoerping: the visitor centre at the mouth of the limestone mine that has shown sculpture
since 1935 (rebildcentret.com).

A white round tower with a band of windows under a flat dark roof, standing on a wider round terrace storey whose arcade reaches
to the second house, an L of white walls under a dark broken roof. The mine is underground and is not drawn; the red-roofed old
farmhouse to the south is left out, as no source says it belongs to the museum's rooms.
Plan: the Esri picture, corrected for its lean of about 3 m (OpenStreetMap's outline has the same shapes, 2 to 4 m off).
Heights are estimated from the drone photograph on visitdenmark.com, with the tower's 19.6 m width as scale: terrace 4.2 m, tower
11.9 m at the edge of its roof, L house 7 m to the break of its roof and about 9 m to the ridge. No architect was found.
`along` runs from the tower to the L house (east-south-east), `out` toward the farmhouse.
"""
import math


def draw(h):
    B = 114
    s = h.site(B, 56.83227, 9.81185)
    p = []

    def add(ring, *r):
        p.append(h.part(ring, *r))

    def slope(pts, base, top, bearing):
        q = h.part(s.ring(pts), base, top, top - base, 'skillion')
        q[5] = bearing % 360
        p.append(q)

    # The terrace storey: a round of 13.3 m radius drawn out to the arcade.
    c, r = (-17, 3.5), 13.3
    ring = [(c[0] + r * math.cos(math.radians(t)), c[1] + r * math.sin(math.radians(t))) for t in range(10, 291, 8)]
    terrace = ring + [(-11.5, -14), (-4.5, -13.6), (-3.8, -4)]
    add(s.ring(terrace), 0, 4.2)
    # The tower: wall, window band set back, roof plate, low cone with its glass top.
    add(s.circle(*c, 9.7), 4.2, 9.6)
    add(s.circle(*c, 9.4), 9.6, 11.5)
    add(s.circle(*c, 9.9), 11.5, 11.9)
    add(s.circle(*c, 9.9), 11.9, 12.7, .8, 'cone')
    # The L house: white walls 3.6 m high, steep roof sides to 7 m, low roof above.
    W, E, N, S, i, j = -3.5, 20, -22.5, 7.5, 7.5, -11     # outer sides, inner corner
    d = 1.2                                               # how far the steep sides lean in
    add(s.ring([(W, N), (E, N), (E, S), (i, S), (i, j), (W, j)]), 0, 3.6)
    add(s.ring([(W + d, N + d), (E - d, N + d), (E - d, S), (i + d, S), (i + d, j - d), (W + d, j - d)]), 3.6, 7)
    slope([(W, N), (E, N), (E - d, N + d), (W + d, N + d)], 3.6, 7, B - 90)
    slope([(E, N), (E, S), (E - d, S), (E - d, N + d)], 3.6, 7, B)
    slope([(i, j), (i + d, j - d), (i + d, S), (i, S)], 3.6, 7, B + 180)
    slope([(W, j), (W + d, j - d), (i + d, j - d), (i, j)], 3.6, 7, B + 90)
    slope([(W, N), (W + d, N + d), (W + d, j - d), (W, j)], 3.6, 7, B + 180)
    add(s.box(W + d, E - d, N + d, j - d), 7, 9.1, 2.1, 'hipped')
    add(s.box(i + d, E - d, N + d, S), 7, 9.1, 2.1, 'hipped')
    o = [s.ring(terrace), s.ring([(W, N), (E, N), (E, S), (i, S), (i, j), (W, j)])]
    mark = ['.#####.....',
            '#######....',
            '#.#.#.#....',
            '#######.##.',
            '###########',
            '###########',
            '#.#.#.#####',
            '#.#.#.##.##']
    # From the south-west, as in the drone photograph.
    return {'o': o, 'p': p, 'v': 24, 'g': mark}
