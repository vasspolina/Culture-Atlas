"""Shimane Art Museum, Matsue: one long curved metal roof on the shore of Lake Shinji.

By Kiyonori Kikutake; opened 1999 (artscape, Panasonic's architecture report). The roof swells inland, falls to a
glass wall on the lake, and runs out in a low arm towards the bridge; a round opening is cut in it at the west end.
The outline is OpenStreetMap's and agrees with the national aerial photograph. Published: the highest point, 16.9 m
above the ground, and a middle roof height of 12.4 m (Matsue's 3D city model, Project PLATEAU, 2024). Estimated from the
museum's own aerial pictures: the course of the roof between those levels, its lake edge (8 m) and the end of the arm
(7.5 m), the depth of the overhang (3.5 m) and the floor inside the round opening. The sculptures on the lawn are left out.
`along` runs east-north-east (75 degrees), the length of the building; `out` runs away from the lake.
"""
import math


def clip(poly, axis, lim, keep_above):
    out = []
    side = (lambda q: q[axis] - lim) if keep_above else (lambda q: lim - q[axis])
    for i, a in enumerate(poly):
        b = poly[(i + 1) % len(poly)]
        da, db = side(a), side(b)
        if da >= 0:
            out.append(a)
        if da * db < 0:
            t = da / (da - db)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def draw(h):
    s = h.site(75, 35.459465, 133.052495)
    lake = [(-56.2, -42.2), (-48, -46), (-40.7, -48.4), (-32.8, -49.8), (-23.6, -49.9), (-16.5, -49.7), (3.4, -47.8),
            (11.5, -47.3), (18.6, -48.2), (24.4, -50.9), (28.9, -55.1), (32.7, -60.7), (34.8, -67.1), (36.9, -82.2)]
    court = [(124.1, -75.4), (111.5, -49.2), (79.1, -49.9), (73.6, -49.7), (67.5, -48.4), (62.4, -46.9), (57.3, -44.2),
             (52.5, -40.9), (48.3, -36.8), (45.2, -32.6), (42, -26.8), (40.3, -22.9), (39.3, -18), (39.1, -15)]
    back = [(39.1, 30.8), (-49.2, 30.7), (-48.5, -12.6), (-48.9, -17.9), (-50.2, -23.6)]
    whole = lake + court + back
    seam = -48
    ca, co, r = -32, -25.8, 11.3        # the round opening
    arc = [(ca + r * math.sin(math.pi * i / 14), co - r * math.cos(math.pi * i / 14)) for i in range(15)]
    p = []
    # Glass and stone walls, set back under the roof on the lake side.
    walls = [(-51.5, -39.5), (-47, -42), (-32.8, -46), (-16.5, -46), (3.4, -44), (12, -43.6), (20, -44.6), (27, -48),
             (32, -53), (36, -60), (38, -67), (40, -78.5), (117, -72.5), (108.5, -52)] + court[2:] + back
    p.append(h.part(s.ring(walls), 0, 7))
    # The roof, in strips across its curve, each sloping to the next.
    prof = [(-50, 8), (-43, 9.3), (-37.1, 10.7), (-26, 12.8), (-14.5, 14.7), (-4, 16.1), (6, 16.9), (16, 16.4), (24, 15), (30.9, 13)]
    main = clip(whole, 1, seam, True)

    def strip(poly, o0, z0, o1, z1):
        q = clip(clip(poly, 1, o0, True), 1, o1, False)
        if len(q) < 3:
            return
        up = z1 > z0
        x = h.part(s.ring(q), 7, max(z0, z1), abs(z1 - z0), 'skillion')
        x[5] = 345 if up else 165      # the side it falls to
        p.append(x)

    for (o0, z0), (o1, z1) in zip(prof, prof[1:]):
        if co - r - .2 < o0 and o1 < co + r + .2:
            strip([(-56.2, -42.2), (ca, -42.2)] + [(2 * ca - a, o) for a, o in arc] + [(ca, 0), (-48.7, 0)] + back[2:], o0, z0, o1, z1)
            strip([(ca, -42.2)] + arc + [(ca, 0), (39.1, 0)] + court[::-1], o0, z0, o1, z1)
        elif o0 < seam:
            strip(lake[:9] + [(20, -48.5), (20, 0), (-48.7, 0)] + back[2:], o0, z0, o1, z1)
            strip(clip(main, 0, 20, True), seam, 8.4, o1, z1)
        else:
            strip(main, o0, z0, o1, z1)
    arm = clip(clip(whole, 1, seam, False), 0, 20, True)
    for a0, z0, a1, z1 in [(20, 9.2, 72, 8.4), (72, 8.4, 125, 7.6)]:
        x = h.part(s.ring(clip(clip(arm, 0, a0, True), 0, a1, False)), 6.6, z0, z0 - z1, 'skillion')
        x[5] = 75
        p.append(x)
    p.append(h.part(s.circle(ca, co, r), 7, 9))
    mark = ['....###....',
            '..#######..',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(whole)], 'p': p, 'v': 135, 'g': mark}
