"""Tekniska museet, Stockholm: Ragnar Hjorth's museum of 1936 (the long front block and the vaulted machine hall behind it)
and Wisdome Stockholm, the hall under a free-form timber roof that Elding Oscarson added in the courtyard (2023).

Plan: OpenStreetMap's outlines, checked against an aerial view. The Wisdome roof, the machine hall's vault and the height of
the hall between are scaled off the architects' elevations and section (roof 48 m long: crown 12.9 m, eaves 3.6 m, cut north
edge 9 m; vault 12.2 m). Estimated: the front block (14 m, from photographs of its storeys and its shadow), its low roof,
and the flat link. Left out: the older yellow and grey ranges on three sides of the court, which stand apart.
`along` runs north down the entrance front (bearing 7.4), `out` runs east; the front is at out = 22.
"""

import math

# Height of the timber roof over its eaves, as a share of the crown's: along its length from the west, and across from the north.
LONG = [(0, 0), (.106, .43), (.19, .78), (.26, .94), (.331, 1), (.444, .93), (.57, .75), (.711, .51), (.852, .26), (1, 0)]
ACROSS = [(0, .59), (.133, .84), (.267, .96), (.4, 1), (.533, .956), (.667, .81), (.8, .53), (.933, .19), (1, 0)]


def curve(c, t):
    for (x0, y0), (x1, y1) in zip(c, c[1:]):
        if t <= x1:
            return y0 + (y1 - y0) * (t - x0) / (x1 - x0)
    return c[-1][1]


def level(c, v):
    """Where a curve first and last reaches v."""
    t = [i / 400 for i in range(401) if curve(c, i / 400) >= v - 1e-9]
    return t[0], t[-1]


def draw(h):
    s = h.site(7.4, 59.3325, 18.1186)
    b, part, ring = s.box, h.part, s.ring
    p = [
        # The front block, its flat edge and the low roof along its middle.
        part(b(-40.8, 47.2, 1.0, 22.0), 0, 14.0),
        part(b(-36.0, 42.5, 4.4, 17.0), 14.0, 16.0, 2.0, 'gabled'),
        # The machine hall: one barrel vault from the ground, and the flat link to the front block.
        part(b(-27.2, 32.0, -31.4, -9.8), 0, 12.2, 12.2, 'round'),
        part(b(-15.6, 19.5, -9.8, 1.0), 0, 6.5),
        # The hall north of the timber roof, with its four long rooflights.
        part(b(7.0, 28.5, -86.6, -39.0), 0, 8.6),
        part(b(-2.0, 7.0, -39.0, -31.0), 0, 4.0),
    ]
    for o in (-80.5, -68.5, -56.5, -45.0):
        p.append(part(b(8.0, 28.0, o - 2.6, o + 2.6), 8.6, 9.8, 1.2, 'gabled'))
    # Wisdome: glass and timber walls, then the roof in level slices.
    A1, O0, L, D = 2.6, -86.7, 47.7, 24.6          # north-west corner, length, depth
    p.append(part(b(A1 - D + 1.2, A1, O0 + 1.2, O0 + L - 1.4), 0, 3.6))
    N = 11
    for k in range(N):
        c = max(k / N, 0.012)
        t0, t1 = level(LONG, c)
        north, south = [], []
        for i in range(23):
            t = t0 + (t1 - t0) * (1 - math.cos(3.14159 * i / 22)) / 2
            y0, y1 = level(ACROSS, min(1, c / max(curve(LONG, t), c)))
            north.append((A1 - D * y0, O0 + L * t))
            south.append((A1 - D * y1, O0 + L * t))
        p.append(part(ring(north + south[::-1]), 3.6 + 9.3 * k / N, 3.6 + 9.3 * (k + 1) / N))
    outline = ring([(-40.8, 1), (-40.8, 22), (47.2, 22), (47.2, 1), (19.5, 1), (19.5, -9.8), (32, -9.8), (32, -31.4), (7, -31.4),
                    (7, -39), (28.5, -39), (28.5, -86.6), (-22, -86.6), (-22, -39), (-2, -39), (-2, -31.4), (-27.2, -31.4),
                    (-27.2, -9.8), (-15.6, -9.8), (-15.6, 1)])
    # The entrance front: long, plain at the top, two bands of windows and the tall glass doorway.
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '#.#.#.#.#.#',
            '#####.#####',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 305, 'g': mark}
