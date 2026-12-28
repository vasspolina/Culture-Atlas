"""Rauma Art Museum, Kuninkaankatu 37, Old Rauma: the Pinnala yard on the little square Hauenguano, an art museum since 1970.

In the middle the two-storey plastered stone house of 1795 under a saddle roof; to its right, round the corner into Itakatu, the one-storey wooden
main building of 1827 with a cut corner and a hipped roof; to its left, past the gate, a wooden house of 1842 with a hipped roof and the long low
outbuilding (1839) that closes the yard on the east.

Measured: every roof slope, ridge and eaves, from the National Land Survey of Finland's open laser scan (2019), above the paving of Hauenguano
(5.8 m above sea): stone house 10.9 m and 8.0 at the eaves, corner building 10.1 and 6.2, left house 8.2 and 5.4, outbuilding 6.4 and 4.2.
Plan from OpenStreetMap, which agrees with the scan. Years from Visit Rauma's page on Pinnala. Estimated: the outbuilding's south end, hidden by
trees in the scan (OpenStreetMap's line is kept). Not drawn: the timber gate, chimneys, the well on the square.

`along` runs east with the front on the square (bearing 83), `out` south, into the yard. Each roof face is one part, a wall-high prism with its
sloping top, cut where two faces meet.
"""


def draw(h):
    s = h.site(83, 61.12819444, 21.5175)
    p = []

    def roof(ring, planes):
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
            import math
            fall = (83 + math.degrees(math.atan2(-f[2], -f[1]))) % 360
            p.append([[s.ring(poly)], 0, round(hi, 2), round(hi - lo, 2), 'skillion', round(fall, 1), 0])

    # the stone house
    stone = [(-7.0, -6.9), (6.8, -7.4), (6.9, 2.9), (-6.8, 3.4)]
    roof(stone, [(11.96, .022, .548), (9.75, -.034, -.552)])
    # the corner building: its wing on Itakatu, then its short front on the square
    wing = [(-16.2, -7.2), (-19.9, -4.3), (-22.6, 20.6), (-8.2, 21.8), (-6.7, 3.0), (-7.0, -7.2)]
    west, east = (17.31, .537, .064), (2.95, -.544, -.059)
    north, south, cut = (9.98, 0, .518), (18.1, 0, -.551), (16.96, .33, .44)
    roof(wing, [west, east, north, south, cut])
    roof([(-13.5, -7.2), (-7.0, -7.2), (-6.7, 3.6), (-9.0, 6.0), (-13.5, 0.5)], [north, (10.42, 0, -.55), cut])
    # the house left of the gate, and the long outbuilding
    roof([(9.9, -8.2), (24.0, -8.2), (24.0, 1.4), (9.9, 1.4)], [(9.65, 0, .529), (7.0, 0, -.465), (1.15, .48, 0), (18.12, -.53, 0)])
    roof([(16.4, 1.4), (24.0, 1.4), (24.0, 31.6), (16.4, 31.6)], [(-4.29, .534, 0), (17.52, -.56, 0)])
    outline = [s.ring([(-16.2, -7.2), (6.8, -7.4), (6.9, 2.9), (-6.7, 3.4), (-8.2, 21.8), (-22.6, 20.6), (-19.9, -4.3)]),
               s.ring([(9.9, -8.2), (24.0, -8.2), (24.0, 31.6), (16.4, 31.6), (16.4, 1.4), (9.9, 1.4)])]
    mark = ['...#####...', '...#####...', '...#.#.####', '##.########', '####.#.#.##', '#.#.######.', '###.#.##.##', '###.##.####']
    return {'o': outline, 'p': p, 'v': 185, 'g': mark}
