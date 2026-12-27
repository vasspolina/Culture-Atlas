"""Alhamra Arts Centre, The Mall, Lahore (Nayyar Ali Dada; Aga Khan Award for Architecture).

A cluster of many-sided brick halls with walls that lean inward, split by tall strips of dark glass: the big hall on
the corner, the smaller hall and the hexagonal gallery behind it, and two chains of octagonal studios to the east.
Sources: photographs on the Aga Khan Development Network's page about the building (the front corner, the south side,
the garden, the studios from above) and on Flickr (the front square on), Esri World Imagery from above, and
OpenStreetMap's outlines, which the brick walls follow at the ground.

Measured: every plan position (traced from the aerial view, 7.5 pixels to the metre). The front wall, 12.3 m, and its corner
piers, 12.9 m, are read off the square-on photograph against the front's width of 29 m. Estimated from the other
photographs by proportion: the stage tower 16 m, the big hall's roof 14.2 m, the smaller hall 10 m and its stage 12 m,
the gallery 8 m, the studios 7 m with drums to 9 m, the eastern hall 11 m, the service block 6 m. The later curved
building north-east of the studios is left out.
The points are in tracing units: x runs north and y runs east.
"""
import math


def draw(h):
    s = h.site(0, 31.55815, 74.32935)
    p = []

    def m(pts):
        return [((x - 600) / 7.5, (y - 600) / 7.5) for x, y in pts]

    def shrink(pts, d):
        """The corners moved about d metres toward the middle."""
        cx, cy = sum(a for a, _ in pts) / len(pts), sum(o for _, o in pts) / len(pts)
        out = []
        for a, o in pts:
            r = math.hypot(a - cx, o - cy)
            out.append((cx + (a - cx) * (1 - d / r), cy + (o - cy) * (1 - d / r)))
        return out

    def lean(pts, top, d, n=3):
        """A block whose walls lean in by d metres on the way up."""
        q = m(pts)
        for i in range(n):
            p.append(h.part(s.ring(shrink(q, d * i / (n - 1)) if i else q), round(top * i / n, 2), round(top * (i + 1) / n, 2)))

    def block(pts, base, top):
        p.append(h.part(s.ring(m(pts)), base, top))

    def octagon(x, y, r, base, top):
        a, o = m([(x, y)])[0]
        p.append(h.part(s.ring([(a + r * math.cos(math.radians(22.5 + 45 * i)), o + r * math.sin(math.radians(22.5 + 45 * i)))
                                for i in range(8)]), base, top))

    # The big hall: the fan of its foyer, set back behind the front, and the seven-sided auditorium.
    lean([(366, 268), (492, 112), (602, 150), (680, 222), (600, 330), (515, 412), (430, 366)], 11.7, 0.8, 2)
    block([(575, 190), (670, 230), (742, 325), (700, 400), (655, 455), (515, 400), (468, 335)], 0, 14.2)
    # Its front: a leaning wall between two strips of glass, with a pier at each corner.
    (ax, ay), (bx, by) = (348, 262), (487, 93)
    ux, uy = bx - ax, by - ay
    k = math.hypot(ux, uy)
    nx, ny = -uy / k * -1, ux / k * -1          # toward the inside
    if nx * (570 - ax) + ny * (300 - ay) < 0:
        nx, ny = -nx, -ny
    for f0, f1, top in ((0, 0.10, 12.9), (0.18, 0.82, 12.3), (0.90, 1, 12.9)):
        for i in range(4):
            e, d0, d1 = 0.012 * i, i * 2.6, 13 + i * 2.6
            g0, g1 = f0 + e, f1 - (e if f1 > 0.85 or f0 > 0.1 else -e)
            if f0 > 0.85:
                g0, g1 = f0 - e, f1 - e
            pts = [(ax + ux * f + nx * d, ay + uy * f + ny * d) for f, d in ((g0, d0), (g1, d0), (g1, d1), (g0, d1))]
            block(pts, round(top * i / 4, 2), round(top * (i + 1) / 4, 2))
    # The side entrances of the big hall, and the stage tower across its back.
    lean([(425, 366), (408, 396), (508, 438), (520, 412)], 10, 0.4, 2)
    lean([(755, 262), (812, 238), (867, 278), (862, 340), (835, 350), (780, 330), (745, 300)], 10, 0.7, 2)
    block([(790, 322), (838, 345), (842, 372), (695, 540), (655, 512), (651, 480)], 0, 16)
    # The hexagonal gallery.
    lean([(608, 457), (538, 492), (513, 583), (600, 650), (690, 603), (692, 550), (650, 500)], 8, 0.9)
    octagon(728, 590, 4.6, 0, 7)
    # The service block, and the smaller hall with its stage.
    block([(842, 372), (993, 490), (938, 562), (880, 515), (838, 565), (838, 600), (790, 590), (735, 520), (700, 535)], 0, 6)
    lean([(700, 635), (688, 765), (770, 843), (895, 795), (908, 695), (850, 612), (765, 625)], 7, 0.8, 2)
    block([(848, 612), (912, 660), (912, 740), (825, 797), (750, 735), (765, 665)], 0, 10)
    block([(880, 515), (998, 605), (998, 640), (965, 672), (838, 590), (838, 562)], 0, 12)
    # The south-eastern chain of octagonal studios: a parapet, a sunken roof and a drum in the middle.
    for x, y, r, dx, dy in ((397, 832, 8.0, 6, 6), (410, 947, 8.0, 5, 2), (535, 1050, 7.9, 10, 2), (650, 1040, 7.9, 6, 5)):
        octagon(x, y, r, 0, 7)
        octagon(x + dx, y + dy, 3.3, 7, 9)
    octagon(430, 1047, 4.0, 0, 8)
    block([(313, 902), (348, 868), (385, 893), (345, 928)], 0, 4)
    # The north-eastern one: the eastern hall with an octagon beside it and two small stair drums.
    octagon(985, 895, 8.3, 0, 7)
    octagon(987, 900, 3.6, 7, 9)
    octagon(890, 1035, 11.0, 0, 7.5)
    octagon(897, 1035, 9.0, 7.5, 11)
    octagon(996, 1002, 3.8, 0, 9)
    octagon(885, 1118, 3.6, 0, 9)
    # The last octagon to the north, with its square annex.
    octagon(1090, 797, 5.8, 0, 6)
    block([(1150, 632), (1206, 674), (1150, 760), (1090, 748), (1088, 716)], 0, 4.5)
    main = [(487, 93), (602, 148), (630, 126), (687, 215), (715, 295), (755, 262), (812, 238), (867, 278), (862, 340), (993, 490),
            (998, 640), (965, 672), (908, 700), (895, 795), (770, 843), (688, 765), (700, 640), (690, 603), (600, 650), (513, 583),
            (538, 492), (608, 457), (508, 438), (408, 396), (425, 366), (348, 262)]
    o = [s.ring(m(main))] + [p[i][0][0] for i in range(len(p)) if p[i][1] == 0 and i >= len(p) - 18]
    mark = ['.#########.',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#']
    return {'o': o, 'p': p, 'v': 39, 'g': mark}
