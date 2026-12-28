"""Museumsberg Flensburg, Museumsberg 1: two large brick buildings side by side on the hill over the town, both used by the museum. South: the
Heinrich-Sauermann-Haus, a long block with a stepped gable in the middle of each front, two corner turrets on the west front and a copper lantern on
the crossing. North: the Hans-Christiansen-Haus, a former school, with two end wings and a hall wing behind.

Measured: plans, the state's open 20 cm aerial and the open LoD2 building model, which agree with OpenStreetMap to about 0.5 m; heights, the
state's open 20 cm surface model of 2024, each house from the ground at its own front (Sauermann: ridges 27.6 and 29.9 m, eaves 18.8, stepped
gables 31.4, turrets 24.3, lantern about 37; Christiansen: ridges 24.1, eaves 17.5, hall 24.3, gables about 25).
Seen: all sides of the Sauermann-Haus, the front, the south end and the forecourt side of the Christiansen-Haus. Estimated: number and size of the
gable steps, the turrets' caps and the lantern's shape. Left out: dormers, oriels, chimneys, outer stairs, pinnacles, and a low flat-roofed
building behind the hall wing, whose use is not known.

In the Sauermann-Haus `along` runs SSE with the front (bearing 162), `out` to the west front; in the Christiansen-Haus `along` runs south-east
(bearing 139.7) to the forecourt, `out` south-west to the hall wing.
"""


def draw(h):
    part, p = h.part, []

    def frame(bearing, lat, lon):
        s = h.site(bearing, lat, lon)

        def tilt(pts, eave, top, d):
            """walls to `eave` and one roof plane up to `top`, falling along d (0 = along, 90 = out)"""
            q = part(s.ring(pts), 0, top, round(top - eave, 2), 'skillion')
            q[5] = round((bearing + d) % 360, 1)
            p.append(q)

        def gable(ring, base, top, rise, d):
            q = part(ring, base, top, rise, 'gabled')
            q[5] = round((bearing + d) % 360, 1)
            p.append(q)
        return s, tilt, gable

    # Heinrich-Sauermann-Haus
    s, tilt, gable = frame(162, 54.78574, 9.43173)
    a0, a1, o0, o1, e = -26.8, 27.3, -9.8, 6.0, 18.8
    tilt([(a0, o0), (a1, o0), (21.5, -2.1), (-21.3, -2.1)], e, 27.6, 270)
    tilt([(a0, o1), (a1, o1), (21.5, -2.1), (-21.3, -2.1)], e, 27.6, 90)
    tilt([(a0, o0), (a0, o1), (-21.3, -2.1)], e, 27.6, 180)
    tilt([(a1, o0), (a1, o1), (21.5, -2.1)], e, 27.6, 0)
    gable(s.box(-6.4, 7.2, -11.2, 5.9), 0, 29.9, 9.1, 0)
    for w0, w1 in ((-11.8, -11.2), (5.9, 6.5)):
        p.append(part(s.box(-6.4, 7.2, w0, w1), 0, 22.6))
        for k in range(1, 7):
            half = 6.8 - .95 * k
            p.append(part(s.box(.4 - half, .4 + half, w0, w1), 22.6 + 1.47 * (k - 1), round(22.6 + 1.47 * k, 2)))
    p.append(part(s.box(-2.4, 2.6, -13.4, -11.8), 0, 8.3))
    for c in (-22.2, 23.1):
        ring = s.ring([(c - 2.8, 6.4), (c - 1.4, 5.0), (c + 1.4, 5.0), (c + 2.8, 6.4), (c + 2.8, 9.2), (c + 1.4, 10.6), (c - 1.4, 10.6), (c - 2.8, 9.2)])
        p += [part(ring, 0, 21.2), part(ring, 21.2, 24.3, 3.1, 'dome')]
    p += [part(s.circle(.2, -2.1, 1.5, 8), 27, 33.6), part(s.circle(.2, -2.1, 1.5, 8), 33.6, 37.0, 3.4, 'dome')]
    o = [s.ring([(a0, o0), (-6.4, o0), (-6.4, -11.8), (-2.4, -11.8), (-2.4, -13.4), (2.6, -13.4), (2.6, -11.8), (7.2, -11.8), (7.2, o0), (a1, o0),
                 (a1, o1), (25.9, o1), (25.9, 9.2), (24.5, 10.6), (21.7, 10.6), (20.3, 9.2), (20.3, o1), (-19.4, o1), (-19.4, 9.2), (-20.8, 10.6),
                 (-23.6, 10.6), (-25.0, 9.2), (-25.0, o1), (a0, o1)])]

    # Hans-Christiansen-Haus: front range
    s, tilt, gable = frame(139.7, 54.78653, 9.43094)
    tilt([(-23.0, -13.7), (24.3, -13.7), (19.2, -8.2), (-18.3, -8.2)], 17.5, 24.1, 270)
    tilt([(-18.3, -8.2), (19.2, -8.2), (14.6, -3.2), (-13.6, -3.2)], 18.2, 24.1, 90)
    # end wings, hipped to the back, each with a gabled bay on its outer side and a flat-roofed strip on its inner side
    for w, x, inn, g, y in ((-23.0, -18.3, -13.8, -24.3, 8.6), (24.3, 19.2, 14.6, 25.3, 9.2)):
        sg = 1 if x > 0 else -1
        d = 0 if x > 0 else 180
        tilt([(w, -13.7), (x, -8.2), (x, 4.3), (w, y)], 17.5, 24.1, d)
        tilt([(inn, -3.2), (x, -8.2), (x, 4.3), (inn, y)], 17.7, 24.1, d + 180)
        tilt([(w, y), (inn, y), (x, 4.3)], 17.5, 24.1, 90)
        lo, hi = sorted((g - .6 * sg, x))
        gable(s.box(lo, hi, -7.2, 2.2), 0, 23.8, 5.8, 90)
        lo, hi = sorted((g, g - .6 * sg))
        gable(s.box(lo, hi, -7.2, 2.2), 0, 25.0, 6.6, 90)
    p += [part(s.box(-13.9, -8.0, -3.6, 0), 0, 19.0), part(s.box(-16.0, -10.9, 0, 2.2), 0, 19.6), part(s.box(11.7, 16.0, -4.5, 2.6), 0, 19.6)]
    # middle bay with its stepped gable
    gable(s.box(-4.7, 5.7, -14.6, -8.0), 0, 24.0, 6.4, 0)
    for half, z0, z1 in ((5.2, 0, 19.6), (2.9, 19.6, 23.0), (1.4, 23.0, 25.2)):
        p.append(part(s.box(.5 - half, .5 + half, -15.2, -14.6), z0, z1))
    # neck and hall wing
    gable(s.box(-4.7, 5.7, -8.0, 11.0), 0, 22.8, 6.2, 0)
    tilt([(-7.2, 6.6), (.4, 13.2), (.4, 22.4), (-7.2, 30.0)], 16.5, 24.3, 180)
    tilt([(8.1, 6.8), (.4, 13.2), (.4, 22.4), (8.1, 30.0)], 16.5, 24.3, 0)
    tilt([(-7.2, 30.0), (8.1, 30.0), (.4, 22.4)], 16.7, 24.3, 90)
    tilt([(-7.2, 6.6), (8.1, 6.6), (.4, 13.2)], 16.5, 24.3, 270)
    o.append(s.ring([(-23.0, -13.7), (-4.7, -13.7), (-4.7, -15.2), (5.7, -15.2), (5.7, -13.7), (24.3, -13.7), (24.3, -7.2), (25.3, -7.2), (25.3, 2.2),
                     (24.3, 2.2), (24.3, 9.2), (14.6, 9.2), (14.6, 2.6), (11.7, 2.6), (11.7, -3.2), (5.7, -3.2), (5.7, 6.6), (8.1, 6.6), (8.1, 30.0),
                     (-7.2, 30.0), (-7.2, 6.6), (-4.7, 6.6), (-4.7, -3.2), (-8.0, -3.2), (-8.0, 0), (-10.9, 0), (-10.9, 2.2), (-13.8, 2.2), (-13.8, 8.6),
                     (-23.0, 8.6), (-23.0, 2.2), (-24.3, 2.2), (-24.3, -7.2), (-23.0, -7.2)]))
    mark = ['.....#.....',
            '.....#.....',
            '#...###...#',
            '##.#####.##',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '#.#######.#',
            '###.#.#.###',
            '#####.#####']
    # From the south-west: the turreted front of the Sauermann-Haus on the right, the Christiansen-Haus behind it on the left.
    return {'o': o, 'p': p, 'v': 25, 'g': mark}
