"""Museum of Kosovo, Pristina: a long yellow building of the 1880s or 1890s (sources disagree), once a military headquarters.

Two storeys stand on a high rusticated basement under a steep slate roof with dormers. The west front steps forward at
both ends and in the middle, where two curved stairs climb to a terrace over a porch of three arches.

Measured: the position and bearing from OpenStreetMap; the depth, the ridge, the bay in the middle of the back and the
sweep of the stairs from Esri's aerial picture. Seen in photographs: the west front, straight on and from both ends (Flickr).
Estimated: the length (41.4 m; the map gives 42.6 m, the blurred aerial picture about 39 m); every height, scaled from
the straight-on photograph against that length; the widths of the bays. The mapped outline includes the stairs. The other
three sides are known from above only: the dormers on the back, seen there as dots, are left out.

`along` runs south with the front from its north end; `out` runs west, towards the forecourt.
"""


def draw(h):
    s = h.site(188.1, 42.6658499, 21.1664727)
    part = h.part
    a0, a1, f = 0.6, 42.0, 23.0     # the two ends, and the plain wall of the front
    m = (a0 + a1) / 2               # the middle

    def slate(b0, b1, o0, o1, eave, cap):
        """The steep lower slope in two steps, then the low hipped roof on it."""
        return [part(s.box(b0 + 0.3, b1 - 0.3, o0 + 0.3, o1 - 0.3), eave, round(eave + 1.7, 1)),
                part(s.box(b0 + 0.8, b1 - 0.8, o0 + 0.8, o1 - 0.8), round(eave + 1.7, 1), round(eave + 3.4, 1)),
                part(s.box(b0 + 1.2, b1 - 1.2, o0 + 1.2, o1 - 1.2), round(eave + 3.4, 1), round(eave + 3.4 + cap, 1), cap, 'hipped')]

    p = [part(s.box(a0, a1, 0, f), 0, 13.8)] + slate(a0, a1, 0, f, 13.8, 3.4)
    # The end bays and the middle bay of the front, and the middle bay of the back.
    for b0, b1, o1 in ((a0, a0 + 8.2, f + 1.0), (a1 - 8.2, a1, f + 1.0), (m - 4.8, m + 4.8, f + 2.6)):
        p.append(part(s.box(b0, b1, f - 6, o1), 0, 14.1))
        p += slate(b0, b1, f - 7, o1, 14.1, 1.2)
    p += slate(m - 4.8, m + 4.8, 0, 8, 14.1, 1.2)
    # The dormers of the front.
    for a, o in ([(a0 + 2.5, 1.0), (a0 + 5.7, 1.0), (a1 - 5.7, 1.0), (a1 - 2.5, 1.0), (m - 1.9, 2.6), (m + 1.9, 2.6)]
                 + [(m + k * d, 0) for k in (-1, 1) for d in (6.3, 8.6, 10.9)]):
        e = 14.1 if o else 13.8
        p.append([[s.box(a - 0.65, a + 0.65, f + o - 2.2, f + o - 0.3)], e + 0.5, e + 3.0, 0.7, 'gabled', 188.1, 0])
    # The porch: four piers and the terrace they carry.
    for a in (m - 4.6, m - 1.9, m + 1.1, m + 3.8):
        p.append(part(s.box(a, a + 0.8, f + 2.6, 29.0), 0, 4.4))
    p.append(part(s.box(m - 4.8, m + 4.8, f + 2.6, 29.0), 4.4, 5.3))
    # The curved stairs, each in six falling steps.
    line = [(4.8, 27.2), (6.7, 27.0), (8.5, 27.1), (10.1, 27.8), (11.4, 29.0), (12.3, 30.5), (12.8, 32.2)]
    for k in (-1, 1):
        for i in range(6):
            (x0, y0), (x1, y1) = line[i], line[i + 1]
            n = []
            for j in (i, i + 1):
                (u0, w0), (u1, w1) = line[max(j - 1, 0)], line[min(j + 1, 6)]
                d = ((u1 - u0) ** 2 + (w1 - w0) ** 2) ** 0.5
                n.append((-(w1 - w0) / d * 1.3, (u1 - u0) / d * 1.3))
            q = [(x0 + n[0][0], y0 + n[0][1]), (x1 + n[1][0], y1 + n[1][1]), (x1 - n[1][0], y1 - n[1][1]), (x0 - n[0][0], y0 - n[0][1])]
            p.append(part(s.ring([(m + k * a, o) for a, o in q]), 0, round(4.7 - 0.82 * i, 2)))
    ring = s.ring([(a0, 0), (a1, 0), (a1, f + 1), (a1 - 8.2, f + 1), (a1 - 8.2, f), (m + 4.8, f), (m + 4.8, 29), (m - 4.8, 29), (m - 4.8, f),
                   (a0 + 8.2, f), (a0 + 8.2, f + 1), (a0, f + 1)])
    # Its mark: the three roofed bays, two rows of windows, and the stairs falling away on both sides.
    mark = ['##..###..##',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#####..#',
            '#.##.#.##.#',
            '###..#..###']
    # From the forecourt.
    return {'o': [ring], 'p': p, 'v': 98, 'g': mark}
