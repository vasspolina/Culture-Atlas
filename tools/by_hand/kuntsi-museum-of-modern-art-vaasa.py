"""Kuntsi Museum of Modern Art, Sisäsatama (the inner harbour), Vaasa: the old customs warehouse on the quay.

A long, low plastered warehouse with brick bands under one saddle roof, hipped at both ends. On each long side three stepped gables stand up
from the eaves (a wide one in the middle, a small one near each end), and one more on each short side. Built in 1879 to Ernst Theodor
Granstedt's design and extended in 1925 (a City of Vaasa brochure on the museum); made into the museum from 2004.

Measured: roof slopes, ridge (11.4 m), eaves (7.0), the gables' steps (8.6 to 8.8) and points (9.4 and 10.5) and the entrance porch (4.0), all
from the National Land Survey of Finland's open laser scans of 2018 and 2021, which agree, above the paving (3.2 m above sea). The scans put
the building about 1.3 m nearer the water than OpenStreetMap's outline does; the scans are kept. Estimated: how thick the gables are, how far
their little roofs run back, the porch posts. Not drawn: roof plant, chimneys, brick bands, the low canopy at the north end, the terrace.

`along` runs south-south-east with the quay (bearing 158.8), `out` towards the water. Each roof face is one wall-high part with its sloping top.
"""
import math

B = 158.8


def draw(h):
    s = h.site(B, 63.09638, 21.600348)
    p = []

    def roof(ring, planes, base=0):
        """A house whose roof is the lowest of several planes, each (c, a, o): height = c + a * along + o * out."""
        z = lambda f, q: f[0] + f[1] * q[0] + f[2] * q[1]
        for f in planes:
            poly = ring
            for g in planes:                                  # keep what lies under every other plane
                if g is f or not poly:
                    continue
                out = []
                for i, a in enumerate(poly):
                    b = poly[(i + 1) % len(poly)]
                    da, db = z(g, a) - z(f, a), z(g, b) - z(f, b)
                    if da >= 0:
                        out.append(a)
                    if da * db < 0:
                        t = da / (da - db)
                        out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
                poly = out
            if len(poly) < 3:
                continue
            lo, hi = min(z(f, q) for q in poly), max(z(f, q) for q in poly)
            fall = (B + math.degrees(math.atan2(-f[2], -f[1]))) % 360
            p.append([[s.ring(poly)], base, round(hi, 2), round(hi - lo, 2), 'skillion', round(fall, 1), 0])

    E, W, N, S = -7.1, 8.4, -44.6, 38.2
    land, water = (10.98, 0, .561), (11.77, 0, -.568)
    roof([(N, E), (S, E), (S, W), (N, W)], [land, water, (27.0, .448, 0), (25.29, -.476, 0)])

    def gable(a0, a1, g0, g1, step, top, ridge, back):
        """A stepped gable on both long sides, with the little roof behind its point."""
        m = (g0 + g1) / 2
        k = (top - step - .3) / (m - g0)
        for wall, d in ((E, 1), (W, -1)):
            o = sorted((wall - .15 * d, wall + .45 * d))
            p.append([[s.box(a0, a1, *o)], 0, step, 0, '', None, 0])
            f = [(step + .3 - k * g0, k, 0), (step + .3 + k * g1, -k, 0)]
            roof([(g0, o[0]), (g1, o[0]), (g1, o[1]), (g0, o[1])], f)
            o = sorted((wall + .45 * d, wall + back * d))
            f = [(ridge - .4 * (m - g0) - .4 * g0, .4, 0), (ridge - .4 * (m - g0) + .4 * g1, -.4, 0)]
            roof([(g0, o[0]), (g1, o[0]), (g1, o[1]), (g0, o[1])], f)

    gable(2.6, 14.2, 5.6, 11.6, 8.8, 10.5, 9.95, 5.6)
    gable(-20.6, -12.8, -18.6, -14.6, 8.6, 9.4, 9.2, 3.9)
    gable(30.4, 36.6, 31.7, 35.5, 8.6, 9.5, 9.2, 3.9)
    gable(-43.4, -36.0, -41.7, -37.6, 8.6, 9.5, 9.2, 3.9)
    # the gables of the two short sides
    for a in ((N - .15, N + .45), (S - .45, S + .15)):
        p.append([[s.box(*a, -3.2, 4.6)], 0, 8.6, 0, '', None, 0])
        roof([(a[0], -1.3), (a[1], -1.3), (a[1], 2.7), (a[0], 2.7)], [(9.19, 0, .3), (9.61, 0, -.3)])
    # the porch over the museum's door, on the land side
    for a in (-18.9, -14.0):
        for o in (-11.9, -7.7):
            p.append(h.part(s.box(a, a + .25, o, o + .25), 0, 3.4))
    p.append([[s.box(-19.2, -13.4, -12.2, -7.1)], 3.4, 4.1, .6, 'hipped', None, 0])
    mark = ['.....#.....', '....###....', '#..#####..#', '###########', '###########', '#.#.#.#.#.#', '#.#.#.#.#.#', '###########', '#.#.###.#.#', '#.#.#.#.#.#']
    return {'o': [s.box(N, S, E, W)], 'p': p, 'v': 225, 'g': mark}
