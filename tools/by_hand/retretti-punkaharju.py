"""Retretti, Tuunaansaarentie 3, Punkaharju: the entrance hall above the art caves, which lie in the rock out of sight.

A one-storey grey boarded hall under a low eight-sided roof, with a gabled bay, hipped at its front, in which the glass doors stand. Retretti's own
site shows it from the forecourt as its entrance, in summer 2026 with the sign "Retretti 1.7.-31.8.2026" over the doors, earlier with "Saimaan
Taideluola" (retretti.fi/ajankohtaista, file name Sisaankaynti_2026). The caves have no outside. The older long exhibition pavilion seen in
photographs of the 1980s and 2000s is not in the present aerial and is not drawn.

Measured: hall roof from 3.6 m at the eaves to 5.9 in the middle, bay eaves 3.4 and ridge 4.8, and the plan (an octagon 22 m across), from
the National Land Survey of Finland's open laser scan of 2021, above the forecourt (95.8 m above sea; the ground falls up to 2 m behind, so
the hall's rear walls are taller than drawn). OpenStreetMap's outline agrees at the bay and is up to 2 m wider at the back; the scan is kept.
Estimated: that the eight sides are equal. Not drawn: the roof vent in the middle.

`along` runs north-east, from the forecourt into the hall (bearing 45); `out` runs to the right of someone walking in.
"""
import math

B = 45


def draw(h):
    s = h.site(B, 61.803333, 29.29)
    p = []
    def roof(ring, planes, base=0, valley=False):
        """A volume whose roof is the lowest (with valley: the highest) of several planes, each (c, a, o): height = c + a * along + o * out."""
        z = lambda f, q: f[0] + f[1] * q[0] + f[2] * q[1]
        for f in planes:
            poly = ring
            for g in planes:                                  # keep what lies under (over) every other plane
                if g is f or not poly:
                    continue
                out = []
                for i, a in enumerate(poly):
                    b = poly[(i + 1) % len(poly)]
                    da, db = z(g, a) - z(f, a), z(g, b) - z(f, b)
                    if valley:
                        da, db = -da, -db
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

    box = lambda a0, a1, o0, o1: [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    a0, o0, r = 77.5, -55.4, 10.9 / math.cos(math.pi / 8)
    hall = [(a0 + r * math.cos(math.radians(22.5 + 45 * i)), o0 + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    p.append(h.part(s.ring(hall), 0, 5.9, 2.3, 'pyramidal'))
    bay = [(61.1, -59.2), (68.5, -59.2), (68.5, -50.0), (61.1, -50.0)]
    roof(bay, [(21.36, 0, .304), (-10.92, 0, -.289), (-25.0, .469, 0)])
    outline = [s.ring([(61.1, -50.0), (61.1, -59.2)] + [(66.6, -59.2),
                       hall[4], hall[5], hall[6], hall[7], hall[0], hall[1], hall[2], hall[3], (66.6, -50.9)])]
    mark = ['.....#.....', '...#####...', '.#########.', '###########', '.#########.', '.#.......#.', '.#.#.#.#.#.', '.#.#.#.#.#.', '.#.#.#.#.#.']
    return {'o': outline, 'p': p, 'v': 25, 'g': mark}
