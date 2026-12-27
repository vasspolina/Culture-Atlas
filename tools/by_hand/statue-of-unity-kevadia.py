"""Statue of Unity, Sadhu Bet, Kevadia (Ekta Nagar), Gujarat (sculptor Ram V. Sutar; built 2014 to 2018).

Vallabhbhai Patel in his shawl, on the museum in the star-shaped base. Published: statue 182 m, base 58 m, 240 m in all
(Wikipedia). The widths of the figure are measured, height by height, on a level view from the front (Flickr) at the
scale those 182 m give; its depths are estimated from three views on the slant (arup.com, volzero.com, Flickr). The base is OpenStreetMap's:
the paved platform on its walls, the museum's star, the deck and the ring of the feet, whose long axis sets the way the
statue faces, southeast towards the dam. How the 58 m divide is read from the photographs: 27 m of rock and wall up to
the platform, 24 m of sloping roofs between ribbed walls, a deck block of 7 m. The sloping roofs are drawn as steps;
the back of the base was seen in no photograph and only follows the plan. The bridge is left out.
`along` runs from the statue's right shoulder to its left, bearing 48; `out` is the way it faces. The base is placed in
metres east and north of 21.837977, 73.71945.
"""
import math


def draw(h):
    lat, lon = 21.837977, 73.71945
    k = math.cos(math.radians(lat)) * 111320
    ll = lambda pts: [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in pts + pts[:1]]
    s = h.site(48, lat, lon - 30.0 / k)
    p = []
    platform = [(24, 23), (58, 30), (97, 36), (99, 19), (103, -7), (106, -27), (68, -33), (37, -39), (28, -42), (-8, -59), (-24, -64), (-35, -63),
                (-43, -56), (-57, -36), (-67, -25), (-82, -11), (-87, -5), (-89, 2), (-87, 8), (-69, 40), (-57, 45), (-44, 51), (-35, 54), (-26, 56),
                (-18, 51), (-14, 47), (1, 25)]
    p.append(h.part(ll(platform), 0, 27.0))
    # The star: its street walls rise to a prow in the middle, and roofs climb from its points to the deck.
    prow = (12, -35)
    mix = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    south, east = (-30, -55), (47, -19)
    n = 8
    for i in range(n):
        t = (i + 0.4) / n
        ring = [mix(south, prow, t), prow, mix(east, prow, t), mix((43, 11), (-4, 0), t), (-7, 17), mix((-28, 45), (-26, 22), t), mix((-61, 33), (-54, 26), t),
                mix((-79, 1), (-55, 3), t), (-54, -22), mix(south, (-31, -28), t)]
        p.append(h.part(ll(ring), 27.0 + 24.0 * i / n, 27.0 + 24.0 * (i + 1) / n))
    p.append(h.part(ll([(47, -19), (48, -25), (66, -22), (77, -20), (76, -14), (58, -17)]), 27.0, 32.0))
    p.append(h.part(ll([(42, 16), (43, 11), (54, 12), (71, 14), (70, 21), (59, 19)]), 27.0, 32.0))
    p.append(h.part(ll([(-2.5, -5.5), (-5.8, 18.7), (-55.3, 27.5), (-55.3, -21), (-31, -29)]), 51.0, 58.0))

    # The figure, cut in level slices. Its outline is read off the front view (enlarged: 1992 rows from the crown to the
    # soles, so 0.0914 m a row, the middle at column 448) at the rows given, and drawn straight between them:
    # (row, left edge, right edge, depth in metres, how far forward its middle lies).
    m = 182.0 / 1992

    def slices(rows, step, square=2.3, sides=20):
        """Slices about `step` metres high; square: 2 is an ellipse in plan, more is a rounded rectangle."""
        top, bottom = rows[0][0], rows[-1][0]
        n = max(1, round((bottom - top) * m / step))
        for i in range(n):
            y0, y1 = top + (bottom - top) * i / n, top + (bottom - top) * (i + 1) / n
            y = (y0 + y1) / 2
            j = max(q for q in range(len(rows) - 1) if rows[q][0] <= y)
            c = (y - rows[j][0]) / (rows[j + 1][0] - rows[j][0])
            left, right, depth, fwd = [u + (v - u) * c for u, v in zip(rows[j][1:], rows[j + 1][1:])]
            mid, r, d = ((left + right) / 2 - 448) * m, (right - left) / 2 * m, depth / 2
            ring = []
            for q in range(sides):
                x, z = math.cos(2 * math.pi * q / sides), math.sin(2 * math.pi * q / sides)
                ring.append((mid + r * math.copysign(abs(x) ** (2 / square), x), fwd + d * math.copysign(abs(z) ** (2 / square), z)))
            p.append(h.part(s.ring(ring), round(58 + (2044 - y1) * m, 2), round(58 + (2044 - y0) * m, 2)))

    # The bare head: crown, brow, jaw and chin; the ears and the nose; the neck in its collar.
    slices([(52, 412, 492, 12, 1.5), (75, 376, 526, 18, 1.8), (105, 358, 543, 21.5, 2), (150, 350, 550, 23, 2.2), (230, 352, 548, 22.5, 2.4), (275, 362, 534, 20, 3),
            (318, 390, 508, 14, 4.5)], 2.3, 2.2)
    slices([(172, 332, 356, 5, 0.5), (255, 340, 360, 4, 0.5)], 7.6, 2, 8)
    slices([(172, 546, 570, 5, 0.5), (255, 542, 562, 4, 0.5)], 7.6, 2, 8)
    slices([(165, 428, 452, 5, 13), (225, 418, 460, 6, 13.2)], 2.8, 2.5, 8)
    slices([(318, 366, 538, 15.5, 0.3), (340, 366, 538, 16, 0)], 2, 2.2)
    # The shoulders and the shawl over them, broad and flat, widening to its hem.
    slices([(340, 340, 572, 17, 0), (372, 266, 640, 19.5, -0.3), (405, 214, 690, 22, -0.5), (440, 192, 710, 23.5, -0.5)], 1.5, 2.8, 24)
    slices([(440, 192, 710, 23.5, -0.5), (500, 169, 722, 25, -0.5), (600, 130, 745, 26.5, -0.5), (700, 91, 771, 27.5, -0.5), (800, 64, 797, 28, -0.5)], 2.8, 2.8, 24)
    slices([(800, 66, 200, 21, -2), (862, 100, 200, 17, -2)], 2.8, 2.6, 16)
    slices([(800, 500, 797, 28, -0.5), (900, 505, 822, 28.5, -0.5), (945, 510, 832, 28.5, -0.5)], 3.3, 2.8, 20)
    # The jacket and the long shirt, flaring to its hem.
    slices([(800, 208, 660, 25.5, 0), (940, 208, 660, 26, 0)], 4.2, 2.7)
    slices([(940, 212, 655, 24.5, 0), (1100, 204, 672, 25, 0), (1200, 172, 684, 26, 0), (1290, 122, 698, 27.5, 0), (1345, 90, 710, 28.5, 0)], 2.9, 2.6)
    slices([(1345, 500, 710, 22, -3), (1385, 600, 710, 14, -6)], 3.6, 2.6, 14)
    # The arms hanging clear of it: sleeve, then the half-closed hand, a little forward.
    slices([(862, 102, 196, 12, 0), (1045, 72, 194, 13, 1.2)], 4.2, 2.4, 12)
    slices([(1045, 88, 190, 9.5, 2.2), (1130, 79, 188, 10, 2.6), (1190, 92, 172, 8.5, 3), (1225, 116, 160, 6, 3.2)], 3.3, 2.3, 12)
    slices([(945, 676, 828, 14, -0.5), (1040, 676, 800, 13, 0.8), (1075, 678, 786, 12, 1.2)], 3, 2.4, 12)
    slices([(1075, 680, 772, 9.5, 2.2), (1130, 682, 764, 9.5, 2.6), (1195, 692, 728, 6, 3)], 3.6, 2.3, 12)
    # The two legs in the folds of the dhoti, parting towards the ankles, and the sandalled feet.
    slices([(1345, 215, 438, 22, -0.5), (1450, 217, 439, 22, -0.5), (1560, 213, 439, 21, -0.5), (1650, 226, 434, 20, -0.5), (1740, 224, 424, 18.5, -0.5), (1800, 243, 412, 16.5, -0.8),
            (1860, 256, 405, 14.5, -1), (1920, 274, 404, 12.5, -1), (1970, 274, 405, 12.5, -0.8)], 5.2, 2.3, 14)
    slices([(1345, 447, 646, 22, -0.5), (1480, 447, 650, 22, -0.5), (1560, 446, 643, 21, -0.5), (1700, 444, 634, 19.5, -0.5), (1760, 448, 624, 18, -0.6), (1820, 460, 611, 16, -0.8),
            (1880, 467, 604, 14.5, -1), (1970, 466, 606, 13, -0.8)], 5.2, 2.3, 14)
    slices([(1970, 268, 406, 16, 1), (2007, 250, 407, 21, 3.5), (2044, 238, 407, 25, 5.5)], 2.3, 2.6, 14)
    slices([(1970, 465, 612, 16, 1), (2007, 465, 640, 21, 3.5), (2044, 465, 668, 25, 5.5)], 2.3, 2.6, 14)
    # The figure from the front: head, shawl, shirt, legs, on its stepped base.
    mark = ['....##.....',
            '....##.....',
            '...####....',
            '..######...',
            '..######...',
            '..######...',
            '...####....',
            '...#.##....',
            '...#.##....',
            '..#######..',
            '###########']
    return {'o': [ll(platform)], 'p': p, 'v': 325, 'g': mark}
