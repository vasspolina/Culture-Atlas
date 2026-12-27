"""Thread, artists' residency and cultural centre, Sinthian, Senegal (Toshiko Mori Architect, completed 2015).

One white building under a thatched roof that rises and falls: two squares joined at a narrow waist, each with a round
open court in it. The roof dips towards each court on the north side and lifts in a hood over its south side, where
the gallery is open. From three aerial photographs (Architect magazine), Iwan Baan's photographs (Domus, Architectural
Record) and Esri's aerial view, which gives the place, the direction and the plan (about 23 by 52 m; the footprint of
11,285 square feet given by World-Architects agrees). OpenStreetMap has only a point, some 45 m to the north.
The courts' width and all the roof's heights are estimates from the photographs. The separate round huts, the ramp
and the long basin are left out.
`along` runs south down the building from the middle of its north end; `out` runs west.
"""
import math

DOWN = 22.5
# Heights every 45 degrees round a court, from south (0) by west (90) and north (180) to east (270).
RIM = [5.0, 5.0, 3.8, 2.9, 2.8, 3.0, 3.7, 4.6]
NORTH = [3.5, 2.4, 2.5, 3.6, 4.2, 5.0, 2.9, 2.8]
SOUTH = [3.6, 3.0, 2.8, 2.8, 3.5, 4.6, 3.4, 2.8]


def at(row, deg):
    i = deg / 45
    a, f = int(i) % 8, i - int(i)
    return row[a] * (1 - f) + row[(a + 1) % 8] * f


def draw(h):
    k = 111320 * 0.97302
    s = h.site(179, h.pin[0] - 16.3 / 111320, h.pin[1] - 8.7 / k)
    part = h.part
    half, court, f = 11.35, 6.5, 0.6                      # half a square, a court's radius, the floor's height
    p = [part(s.box(-1.4, 24.4, -12.8, 12.8), 0, f), part(s.box(24.4, 26.6, -10, 10), 0, f), part(s.box(26.6, 52.4, -12.8, 12.8), 0, f)]
    outline = []
    for centre, outer, soft, shut in ((11.35, NORTH, 0, range(5, 14)), (39.6, SOUTH, 180, list(range(0, 7)) + list(range(10, 16)))):
        def edge(deg):
            t = math.radians(deg)
            r = half / max(abs(math.cos(t)), abs(math.sin(t)))
            # the two corners at the waist are rounded off
            if abs((deg - soft + 180) % 360 - 180) < 75:
                r = min(r, 12.2)
            return centre + r * math.cos(t), r * math.sin(t)

        def rim(deg):
            t = math.radians(deg)
            return centre + court * math.cos(t), court * math.sin(t)
        for i in range(16):
            a, b, m = i * DOWN, (i + 1) * DOWN, (i + 0.5) * DOWN
            hi_in, hi_out = at(RIM, m), at(outer, m)
            lo, top = min(hi_in, hi_out), max(hi_in, hi_out)
            ring = s.ring([rim(a), edge(a), edge(b), rim(b)])
            q = part(ring, round(f + lo - 0.4, 2), round(f + top, 2), round(top - lo, 2), 'skillion')
            q[5] = round((179 + m + (0 if hi_in > hi_out else 180)) % 360, 1)
            p.append(q)
            if i in shut:                                  # rooms under the roof; elsewhere the gallery is open
                p.append(part(ring, f, round(f + lo - 0.4, 2)))
        for deg in (-60, -20, 20, 60):                     # the columns under the hood
            t = math.radians(deg)
            a, o = centre + (court + 0.4) * math.cos(t), (court + 0.4) * math.sin(t)
            p.append(part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), f, round(f + at(RIM, deg % 360) - 0.5, 2)))
        outline.append([edge(i * DOWN) for i in range(16)])
    # The waist: a low saddle of roof on columns between the two squares.
    p.append(part(s.box(20.8, 30.2, -5.6, 5.6), f + 2.9, f + 3.5))
    p.append(part(s.ring([(20.4, -8.6), (25.5, -7.2), (30.6, -8.6), (30.6, 8.6), (25.5, 7.2), (20.4, 8.6)]), f + 2.4, f + 2.9))
    for a in (24.0, 27.0):
        for o in (-6.6, 6.2):
            p.append(part(s.box(a - 0.2, a + 0.2, o, o + 0.4), f, f + 2.4))
    mark = ['...........',
            '.####......',
            '##..###....',
            '#....##....',
            '##..#######',
            '.#####..##.',
            '...###...#.',
            '....###.##.',
            '.....####..']
    o = [s.box(-1.4, 52.4, -12.8, 12.8)]
    return {'o': o, 'p': p, 'v': 145, 'g': mark}
