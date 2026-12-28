"""Nelimarkka Museum, Pekkolantie 115, Alajärvi: a white museum of 1964 by Hilding Ekelund, and the later white hall joined to it.

The front is one long wall whose single roof slope climbs away from the visitor and breaks off at the back over a high window; behind it lie
two lower exhibition rooms whose slopes rise towards a flat strip in the middle. A balcony on two columns shelters the door. South-east of it
a passage leads to the hall added after 2010 (OpenStreetMap), whose roof is folded like a shallow valley. Architect and year from the
museum's history as given by a web search and Visit Seinäjoki Region.

Measured: every roof slope and level, from the National Land Survey of Finland's open laser scan of 2021, above the lawn in front (116.9 m
above sea): front roof from 6.3 m at the wall to 7.7, rooms behind 5.8 to 7.8, middle strip 5.1, later hall 3.6 to 5.2, its raised corner
6.2. The ground falls 1 to 3 m behind the building and below the later hall, which is drawn down to the front lawn's level only. Plan from the
scan and OpenStreetMap, which agree within 0.5 m. Estimated from photographs: the balcony's columns and thickness. Not drawn: chimney, column
monument, fence, railings, a light roof the scan shows over the garden terrace and no photograph does.

`along` runs east-north-east with the front (bearing 59.9); `out` runs away from the road, down the slope.
"""
import math

B = 59.9


def draw(h):
    s = h.site(B, 63.015, 23.835)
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
    # the front hall
    roof(box(-11.5, 12.2, -11.7, -6.2), [(9.27, 0, .256)])
    # behind it, from west to east: a room, the low strip, the higher one, two more rooms
    roof(box(-11.0, -1.9, -6.2, 5.2), [(8.12, .179, 0)])
    p.append(h.part(s.box(-1.9, 2.1, -6.2, 7.4), 0, 5.1))
    p.append(h.part(s.box(2.1, 4.9, -6.2, 9.9), 0, 7.2))
    roof(box(4.9, 12.2, -6.2, -.1), [(6.15, 0, -.255)])
    roof(box(4.9, 12.2, -.1, 10.2), [(5.41, .076, 0)])
    p.append(h.part(s.box(-11.4, -1.9, 5.2, 8.8), 0, 1.6))
    # the balcony over the door
    p.append(h.part(s.box(-8.0, -2.0, -13.9, -11.7), 2.4, 2.9))
    for a in (-7.0, -3.4):
        p.append(h.part(s.circle(a, -13.4, .28, 10), 0, 2.4))
    # the passage and the later hall
    p.append(h.part(s.box(12.2, 17.9, 3.1, 5.2), 0, 2.7))
    roof(box(17.9, 26.6, -15.6, 10.3), [(.52, .174, 0), (1.0, 0, -.267), (2.2, 0, .26)], valley=True)
    p.append(h.part(s.box(25.9, 30.3, -.6, 5.8), 0, 6.2))
    outline = [s.ring([(-11.5, -11.7), (12.2, -11.7), (12.2, 3.1), (17.9, 3.1), (17.9, -15.6), (26.6, -15.6), (26.6, -.6), (30.3, -.6), (30.3, 5.8),
                       (26.6, 5.8), (26.6, 10.3), (17.9, 10.3), (17.9, 5.2), (12.2, 5.2), (12.2, 10.2), (4.9, 10.2), (4.9, 9.9), (2.1, 9.9),
                       (2.1, 7.4), (-1.9, 7.4), (-1.9, 8.8), (-11.4, 8.8), (-11.4, -6.2)])]
    mark = ['.......####', '...########', '###########', '#.##.##.###', '##########.', '##########.', '..#####.##.', '#.#.#.#.##.', '#.#.#.#.##.']
    return {'o': outline, 'p': p, 'v': 118, 'g': mark}
