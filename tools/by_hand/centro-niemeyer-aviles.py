"""Centro Niemeyer, Avilés: Oscar Niemeyer's cultural centre on the ría, opened in 2011. Five white concrete things on one
open plaza: the auditorium, the dome, the look-out tower, the long curved building and the walkway roof between them.

Sources: plan positions from OpenStreetMap (each piece is mapped, without heights), checked against the Spanish national
aerial photograph (PNOA), whose shadows also give heights; photographs on Wikimedia Commons of the tower, the auditorium,
the plaza with the dome, and the curved building. Published: the tower is 20 m high (Spanish Wikipedia), which sets the
scale of the shadows. Estimated from those shadows and the photographs: the auditorium's crest 24 m, the dome 15.5 m, the
curved building 6.5 m, the walkway roof 3.9 m, the tower's disc 22 m across and 4.8 m deep, its column and winding ramp.
The openings at the foot of the dome, the round benches of the plaza and the posts of the walkway roof (their number is
a guess) are simplified or left out.

`along` runs east from the pin and `out` runs south; the corners below are written (east, north) and turned by R().
"""
import math


def draw(h):
    s = h.site(90)
    p = []

    def R(pts):
        return s.ring([(e, -n) for e, n in pts])

    def lerp(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    def walk(line, t):
        """The point a share t of the way along a line of points."""
        d = [math.dist(a, b) for a, b in zip(line, line[1:])]
        left = t * sum(d)
        for a, b, w in zip(line, line[1:], d):
            if left <= w:
                return lerp(a, b, left / w)
            left -= w
        return line[-1]

    # The auditorium: a wave that stands up from the plaza at its north-west front, rounds over and runs down to the ground
    # along a wide arc in the south-east. Cut across into bands and along into three, every piece one sloping plane.
    west = [(6.7, -46.5), (19.2, -68.4), (22.0, -78.6), (21.1, -95.8), (18.6, -110.0)]
    east = [(31.4, -29.2), (46.4, -49.1), (56.4, -56.7), (70.0, -60.8), (85.5, -65.0)]
    arc = [(18.6, -110.0), (28.7, -111.1), (39.7, -109.9), (50.9, -106.9), (60.6, -99.8), (69.9, -93.7), (77.1, -83.4), (82.5, -73.6), (85.5, -65.0)]

    def spot(f, g):
        a, b = walk(west, f), walk(east, f)
        e = lerp(a, b, g)
        x, y = walk(arc, g), lerp(west[-1], east[-1], g)
        return (e[0] + (x[0] - y[0]) * f * f, e[1] + (x[1] - y[1]) * f * f)

    bands = [(0.0, 14.0), (0.018, 19.0), (0.05, 22.0), (0.12, 24.0), (0.22, 22.6), (0.34, 20.0), (0.48, 16.2), (0.62, 11.9),
             (0.76, 7.4), (0.89, 3.3), (1.0, 0.3)]
    for (f0, h0), (f1, h1) in zip(bands, bands[1:]):
        for g0, g1 in ((0, 1 / 3), (1 / 3, 2 / 3), (2 / 3, 1)):
            q = h.part(R([spot(f0, g0), spot(f0, g1), spot(f1, g1), spot(f1, g0)]), 0, max(h0, h1), abs(h1 - h0), 'skillion')
            a, b = spot(f0, (g0 + g1) / 2), spot(f1, (g0 + g1) / 2)
            down = math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) + (180 if h1 > h0 else 0)
            q[5] = round(down % 360, 1)
            p.append(q)

    # The dome: a shallow cap, 57 m across.
    p.append(h.part(s.circle(-40.4, -51.5, 28.4, 40), 0, 1.6))
    top, r = 15.5, 28.4
    ball = (r * r + top * top) / (2 * top)
    levels = [0, 2.6, 5.2, 7.7, 10.0, 12.0, 13.6, 14.8, 15.5]
    for z0, z1 in zip(levels, levels[1:]):
        w = math.sqrt(max(0.0, ball ** 2 - (ball - top + (z0 + z1) / 2) ** 2))
        p.append(h.part(s.circle(-40.4, -51.5, round(w, 2), 40), z0, z1))

    # The tower: a column, the ramp winding one and a half times round it, the disc with its ring of windows.
    c = (-40.3, 10.5)
    p.append(h.part(s.circle(*c, 2.3, 20), 0, 15.0))
    n = 14
    for i in range(n):
        a1 = -70 - i * 41
        z = 0.2 + i * 0.93
        p.append(h.part(s.arc(*c, 2.3, 5.2, a1 - 41, a1, 5), z, z + 1.3))
    p.append(h.part(s.circle(*c, 5.4, 28), 13.6, 14.4))
    p.append(h.part(s.circle(*c, 8.6, 32), 14.4, 15.2))
    p.append(h.part(s.circle(*c, 11.0, 36), 15.2, 16.2))
    p.append(h.part(s.circle(*c, 10.6, 36), 16.2, 18.8))
    p.append(h.part(s.circle(*c, 11.0, 36), 18.8, 20.0))

    # The curved building, glass under a flat roof that stands out over it on the plaza side.
    outer = [(34.5, 67.6), (45.7, 60.6), (57.0, 53.4), (64.4, 45.6), (74.3, 32.7), (83.3, 19.9), (88.9, 6.5), (92.8, -8.2), (94.6, -22.8)]
    inner = [(74.6, -25.9), (72.9, -11.3), (69.5, 0.2), (64.9, 12.0), (58.0, 22.1), (51.4, 30.1), (43.1, 37.4), (35.6, 43.0), (25.2, 49.8)]
    glass = [(76.6, -25.5), (74.9, -10.8), (71.4, 1.1), (66.7, 13.0), (59.7, 23.3), (52.9, 31.6), (44.4, 39.0), (36.7, 44.8), (26.3, 51.8)]
    p.append(h.part(R(outer + glass), 0, 5.4))
    p.append(h.part(R(outer + inner), 5.4, 6.5))

    # The walkway roof from the dome to the auditorium.
    roof = [(70.0, -60.8), (55.7, -48.9), (46.4, -33.5), (40.6, -12.1), (31.8, 8.6), (19.5, 21.2), (3.9, 30.1), (-15.8, 37.4),
            (-21.2, 30.5), (-29.5, 25.2), (-21.4, 22.8), (-3.0, 21.0), (8.9, 17.3), (21.0, 8.6), (27.7, -0.4), (35.5, -23.9),
            (48.5, -50.7), (56.4, -56.7)]
    p.append(h.part(R(roof), 3.3, 3.9))
    for e, q in ((-8, 27.5), (12, 21.0), (27, 6.0), (36, -12.0), (44, -37.0)):
        p.append(h.part(s.circle(e, -q, 0.7, 8), 0, 3.3))

    outlines = [R(east[::1] + arc[::-1] + west[::-1]), s.circle(-40.4, -51.5, 28.4, 40), s.circle(*c, 11.0, 36), R(outer + inner)]
    # Its mark: the tower with its disc and ramp, the wave of the auditorium beside it.
    mark = ['######.....',
            '######.....',
            '######.....',
            '..##...##..',
            '..##..####.',
            '.####.####.',
            '..##..#####',
            '..##..#####',
            '.####.#####',
            '..##..#####',
            '..##..#####']
    # From the ria side, looking south-east: dome on the left, tower in front, the auditorium's raised front behind it.
    return {'o': outlines, 'p': p, 'v': 125, 'g': mark}
