"""The Neon Museum, Las Vegas: the visitors' centre, which is the shell-shaped lobby of the La Concha Motel (Paul Revere Williams, 1961), cut into
eight pieces, moved here from the Strip and opened in 2012 with a plain new building behind it (neonmuseum.org, Wikipedia).

The shell is three equal vaults side by side round one low point, each a thin saddle: it rises outwards along its middle and falls to its sides, so
the valleys between come down to the ground as feet, and the front edges stand up in points.

Plan and heights: measured on the open USGS laser survey of Clark County (2022) and moved about 1.3 m to sit on OpenStreetMap's outline (way
543178405). One curved surface fitted to all three vaults follows the survey to about 0.2 m: 5.5 m at the low point, 9.1 at the three tips.
Metres above the ground in front. The wall behind the shell 7.15, the low roofs 4.6, the long fin wall 6.45, the hall 7.05 falling to 6.4.
Estimated from photographs (atomic-ranch.com, structurae.net, travelnevada.com): the line of the glass walls under the shell, about 9 m from the
low point, and the feet. The thin slab along the east
wall is seen only in the survey. The shell is drawn in flat pieces, solid behind the glass line and thin in front of it.
Left out: the boneyard with its signs, its fences, roof machinery, awnings.

Shell: `along` runs south-west, `out` runs north-west to the road; the building behind has its own bearing. 0, 0 is 36.17681, -115.135308.
"""
from math import atan2, cos, degrees, hypot, radians, sin


def draw(h):
    s = h.site(235, 36.17681, -115.135308)
    b = h.site(114, 36.17681, -115.135308)
    P = h.part
    A, O = -9.0, 21.75                               # the low point where the three vaults meet
    T = 3 ** -0.5                                    # each vault is 60 degrees wide

    def z(x, y):                                     # x along the middle of a vault, y across it
        return Z0 + Z1 * x * x + Z2 * y * y + Z3 * y ** 4

    def edge(y):                                     # the front edge
        return 13.2 - 0.148 * y * y

    p = []
    for turn in (30, 90, 150):
        c, n = cos(radians(turn)), sin(radians(turn))
        for side in (-1, 1):
            for x0, x1, cuts in ((0, 4.5, (0, 1.3, 2.6)), (4.5, 9, (0, 1.3, 2.6, 3.9, 5.2)), (9, None, (0, 1.3, 2.2, 2.9, 3.5, 4.1, 4.7, 5.35))):
                for y0, y1 in zip(cuts, cuts[1:]):
                    far = (edge(y0), edge(y1)) if x1 is None else (x1, x1)
                    near = (max(x0, y0 / T), max(x0, y1 / T))
                    q = [(near[0], y0), (far[0], y0), (far[1], y1), (near[1], y1)]
                    if x0 < y1 / T and y0 / T < x0:
                        q.append((x0, x0 * T))
                    q = [v for i, v in enumerate(q) if hypot(v[0] - q[i - 1][0], v[1] - q[i - 1][1]) > 0.05]
                    # The flat piece that touches the surface at the middle of this one.
                    mx, my = sum(v[0] for v in q) / len(q), sum(v[1] for v in q) / len(q)
                    gx, gy = 2 * Z1 * mx, 2 * Z2 * my + 4 * Z3 * my ** 3
                    mid = sum(z(*v) for v in q) / len(q)
                    hs = [mid + gx * (v[0] - mx) + gy * (v[1] - my) for v in q]
                    lo, hi = round(min(hs), 2), round(max(hs), 2)
                    base = 0 if x1 or y1 > 5 else round(max(0, lo - 0.25), 2)
                    ring = s.ring([(A + x * c - side * y * n, O + x * n + side * y * c) for x, y in q])
                    part = P(ring, base, hi, round(hi - max(lo, base + 0.05), 2), 'skillion')
                    da, do = -(gx * c - side * gy * n), -(gx * n + side * gy * c)       # downhill
                    part[5] = round((235 + degrees(atan2(do, da))) % 360, 1)
                    p.append(part)
    hall = P(b.box(-1, 9.4, -22.5, -6.1), 0, 7.05, 0.65, 'skillion')
    hall[5] = 114
    p += [P(s.box(-15, -2.4, 17.4, 22.2), 0, 7.15),
          P(b.ring([(-14.3, -11.4), (-7.2, -6.3), (-7.2, -22.3), (-8.2, -21.3)]), 0, 4.6),
          P(b.ring([(-14.3, -11.4), (-7.2, -6.3), (-7.2, -6.8), (-14, -11.7)]), 4.6, 5.3),
          P(b.box(-7.2, -6.5, -23.4, -6.2), 0, 6.45),
          P(b.box(-6.5, -1, -22.6, -6.2), 0, 4.6), P(b.box(-6.5, -1, -6.6, -6.2), 4.6, 5.3), P(b.box(-6.5, -1, -22.6, -22.2), 4.6, 5.3),
          hall, P(b.box(9.4, 11.1, -22.4, -6.1), 3.45, 3.7)]
    rim = []
    for turn in (30, 90, 150):
        c, n = cos(radians(turn)), sin(radians(turn))
        rim += [s.at(A + edge(y) * c - y * n, O + edge(y) * n + y * c) for y in (-5.35, -3.9, -2.6, -1.3, 0, 1.3, 2.6, 3.9, 5.35)]
    back = [b.at(*v) for v in ((-14.3, -11.4), (-7.2, -6.2), (9.4, -6.1), (9.4, -22.5), (-7.2, -22.6))]
    o = rim + back[::-1]
    return {'o': [o + [o[0]]], 'p': p, 'v': 145,
            'g': ['.....#.....',
                  '....###....',
                  '#...###...#',
                  '##.#####.##',
                  '##.##.##.##',
                  '.####.####.',
                  '.###...###.',
                  '.##.....##.',
                  '.##.....##.']}


Z0, Z1, Z2, Z3 = 5.45, 0.0214, -0.2431, 0.00103
