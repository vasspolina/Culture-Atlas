"""Marta Herford, Goebenstraße 2 to 10, Herford: Frank Gehry's museum of 2001 to 2005, windowless brick galleries under steel roofs that
lie on them like loose sheets, brick towers with sunk roofs over the rooms, the steel dome of the central hall with its slanted
window, and the white clothing factory of 1959 (Walter Lippold) kept behind them, screened by a curving steel sheet with the name.

Measured: the outline from OpenStreetMap, checked against the state aerial; every roof sheet and tower top is a flat plane fitted to
North Rhine-Westphalia's 0.5 m surface model (sheets 5 to 14 m, towers 12 to 18.5 m, dome 22.5 m, factory 18.4 m).
Seen: all sides from the air, the street front and the entrance court. Dates and architects: the museum's and other architecture pages,
which do not agree on the factory (1959 or the 1930s).
Estimated: the facets of the dome (its bright steel left gaps in the measurements), the rims of the towers (1.1 m wide, 1 m high).
Simplified: the real sheets are curved and stand out past the walls, and the towers widen or lean as they rise; here they are flat
and upright. The struts behind the steel sheet, roof plant and roof lights on the towers are left out. Level 0 is the
forecourt, 63.9 m above sea; the river side lies about 0.7 m lower.

`along` runs with Goebenstraße (bearing 24), `out` runs from the street towards the river Aa.
"""


def draw(h):
    import math
    s = h.site(24, 52.1209, 8.66787)
    b, r, part = s.box, s.ring, h.part

    def plane(pts, base, lo, hi, down):
        """walls from base up to one slanting plane, its lowest and highest corner at lo and hi, falling towards `down`"""
        q = part(r(pts), base, hi, round(hi - lo, 1), 'skillion')
        q[5] = down % 360
        return q

    # roof sheets on the brick galleries: outline, lowest and highest corner, bearing they fall towards
    sheets = [
        ([(-10, -5.9), (-2.5, -7.5), (3.4, -8.7), (5.7, -5.2), (5, 0), (0, 0), (-9.2, 3.9), (-10.3, -0.7)], 4.6, 11.0, 312),
        ([(5.7, -5.2), (8.7, -6.4), (18, -8.1), (18.5, -4.9), (18.6, 2), (5, 2)], 4.9, 9.3, 314),
        ([(18.5, -4.9), (24, -5.4), (24, 8.5), (18.6, 2)], 5.6, 12.9, 256),
        ([(24, -5.4), (29, -5.6), (29, 11), (24, 8.5)], 7.5, 14.3, 270),
        ([(29, -5.6), (35.5, -5.4), (35.4, 2.7), (34.3, 11.3), (29, 11)], 8.6, 12.7, 297),
        ([(26.2, 11.5), (32, 11.2), (32.4, 25.5), (28.9, 21.6)], 6.7, 8.7, 4),
        ([(19.3, 12.5), (25, 11.5), (28.9, 21.6), (24, 24), (20.7, 24)], 11.3, 13.8, 333),
        ([(-15.3, 4.5), (-8.8, 4.1), (-6, 8), (-9, 18.4), (-12.4, 18.3), (-12.2, 16.4), (-13.3, 11.6)], 6.7, 9.5, 166),
        ([(-14.5, 18.5), (-8, 17), (-6, 27), (1, 29), (-1, 37.9), (-9.4, 37.9), (-12.1, 31.8), (-13.8, 25.8)], 7.5, 10.7, 212),
        ([(-9.4, 37.9), (3.5, 37.5), (11.5, 37), (-5.5, 52), (-14.6, 50.4)], 4.9, 12.8, 212),
        ([(11.5, 37), (14.5, 35), (15.2, 46.2), (12.7, 48.4), (8.3, 53.5), (-5.5, 52)], 5.1, 12.4, 91),
        ([(1, 29), (2.8, 26), (13.3, 30), (14.5, 35), (11.5, 37), (3.5, 37.5), (-1, 37.9)], 12.3, 15.0, 36),
        ([(13.3, 30), (20.5, 24.5), (23.4, 25), (23.2, 35), (14.5, 35)], 8.1, 12.7, 344),
        ([(5, 2), (9, 2), (18, 8), (19.3, 12.5), (4.5, 12)], 12.9, 14.5, 290),
        ([(-3, 14), (2, 9), (4.5, 12), (4.5, 24), (-1, 19)], 12.7, 14.9, 150),
        ([(44.2, -5.6), (53, -7.4), (53, 1), (45.2, 3)], 10.7, 11.3, 347),
        ([(53, -7.4), (62.1, -8), (63.9, 8.4), (58, 8), (53, 1)], 5.9, 11.2, 360),
        ([(45.2, 2), (49, 3), (52.3, 12), (52.3, 16.5), (46.1, 19.5), (45.7, 4.3)], 6.5, 11.4, 176),
        ([(52.3, 12), (58, 8), (61, 8.4), (60.5, 22), (57.5, 23), (52.3, 19)], 9.4, 13.6, 333),
        ([(61, 8.4), (63.9, 8.4), (64.3, 26.7), (62, 26.7), (60.5, 22)], 7.4, 9.5, 9),
        ([(48.3, 20.5), (52.3, 18), (57.5, 23), (60.5, 22), (61.5, 26), (48.3, 26.5)], 9.3, 10.2, 132),
    ]
    p = [plane(q, 0, *t) for q, *t in sheets]
    # towers: the sunk roof, and the rim round it
    towers = [
        ([(48, 4.6), (49.2, 1.1), (53.2, -0.2), (56.7, 1.1), (58.4, 4.6), (58.5, 9.1), (55.7, 11.6), (52.2, 11.9), (49.5, 9.1)], 13.7, 17.4, 267),
        ([(18, 7.4), (21.2, 1.5), (24.2, 0.9), (27.2, 2.6), (28.1, 6.4), (26.2, 10.6), (22.7, 12.6), (19, 11.4)], 14.4, 18.5, 180),
        ([(8.8, -0.2), (10, -3.2), (14, -4.7), (17, -3.7), (18.7, 0.8), (18, 5.8), (15.5, 7.8), (9, 5.3)], 12.6, 13.7, 347),
        ([(-0.5, 5.2), (0.2, 1.5), (4, -1.2), (6.5, 1.2), (8.3, 5.7), (3, 10.8), (0.5, 9.2)], 13.4, 15.8, 5),
        ([(-11, 11.8), (-9.3, 8.8), (-4.8, 6.8), (-0.8, 8.8), (1.7, 11.3), (-1.8, 15.3), (-1.3, 18.6), (-7.3, 17.3)], 11.6, 15.0, 240),
        ([(-6.4, 23.5), (-4.1, 20.7), (-1.1, 20), (-0.6, 23), (4.4, 23.5), (4.2, 24.8), (0.4, 27), (-2.6, 28.6), (-5.6, 27.2)], 13.8, 17.6, 313),
    ]
    for q, lo, hi, down in towers:
        ca, co = sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q)
        ins = []
        for x, y in q:
            d = math.hypot(x - ca, y - co)
            ins.append((x + (ca - x) * 1.1 / d, y + (co - y) * 1.1 / d))
        p.append(plane(q, 0, lo - .2, hi - .2, down))
        p.append(plane(q + [q[0]] + [ins[0]] + ins[::-1], lo - .3, lo + .9, hi + .9, down))
    # the dome: seven slanting faces up to a tilted top with the window
    foot = [(5.5, 12), (18.5, 12.5), (20.8, 20), (20.5, 25.5), (14.5, 30), (7, 26), (4.6, 20)]
    top = [(8.8, 17), (17, 15.8), (19, 20), (17.2, 24.5), (13.8, 27), (10, 24), (9, 20.5)]
    p.append(part(r(foot), 0, 14))
    for i in range(7):
        a, c, e, f = foot[i], foot[(i + 1) % 7], top[(i + 1) % 7], top[i]
        t = math.degrees(math.atan2(-(c[0] - a[0]), c[1] - a[1]))    # outward, from along towards out
        p.append(plane([a, c, e, f], 14, 14, 21.3, 24 + t))
    p += [part(r(top), 14, 21.3), plane(top, 21.3, 21.3, 22.7, 354)]
    p.append(plane([(12, 20.6), (17.2, 17), (18.2, 20.3), (16.4, 24)], 21.3, 21.9, 23, 114))

    # the entrance canopy, rising to the steel sheet
    p.append(plane([(32.2, 19.4), (39.2, 18.7), (46.5, 19.7), (47, 26.5), (32.2, 26.5)], 0, 3.6, 7.6, 294))
    # the low roof between the galleries and the factory, and the steel sheet standing over it
    p.append(part(b(23.3, 61.3, 26.5, 31.3), 0, 6.5))
    line = [(23.6, 24.2), (28, 24.9), (32, 26.3), (37, 26.7), (42, 26.4), (47, 26.6), (52, 26.8), (56, 25.8), (60, 24.3), (63, 24.2)]
    p.append(part(r(line + [(x, y + .5) for x, y in reversed(line)]), 6, 17.8))
    # the factory
    p += [part(b(23.1, 56, 31.2, 50.4), 0, 18.4), part(b(56, 63, 31.2, 37.4), 0, 18.4), part(b(56, 62.8, 37.4, 46.5), 0, 16.1),
          part(b(56, 62.7, 46.5, 50.6), 0, 2.5), part(b(15.3, 23.1, 34.8, 47), 0, 18.4)]
    mark = ['...........',
            '......#....',
            '.....###...',
            '.###.######',
            '.######.###',
            '###########',
            '#.#.#.#.#.#',
            '#.###.###.#',
            '###########',
            '####...####',
            '###########']
    o = [r([(15.2, 46.2), (12.7, 48.4), (8.3, 53.5), (-7.7, 51.6), (-14.6, 50.4), (-9.4, 37.9), (-12.1, 31.8), (-13.8, 25.8), (-14.5, 18.5),
            (-12.4, 18.3), (-12.4, 14.7), (-15.3, 4.5), (-8.8, 4.1), (-10.3, -.7), (-10, -5.9), (3.4, -8.7), (5.7, -5.2), (18, -8.1),
            (18.4, -4.9), (35.5, -5.4), (34.3, 11.3), (32, 11), (32.2, 19.4), (46.1, 19.7), (45.7, 4.3), (44.2, -5.6), (53, -7.4),
            (62.1, -8), (63.9, 8.4), (64.3, 26.7), (61.3, 27.3), (61.3, 31.2), (63, 31.2), (62.7, 50.6), (23.1, 50.4), (23.1, 47),
            (15.3, 47)])]
    # From above Goebenstraße: galleries and towers in front, the entrance court between them, the factory behind.
    return {'o': o, 'p': p, 'v': 95, 'g': mark}
