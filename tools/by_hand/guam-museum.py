"""Guam Museum (Senator Antonio M. Palomo Guam Museum), Hagatna (Andrew Laguana, of Laguana + Cristobal; opened 2016).

Two tall white blocks with curved fronts, open like a book, and between them a pointed vault pierced with diamonds, over
a glazed hall; behind, a walk between two pergolas and a lower wing. The plan is read off Esri World Imagery, which
agrees with OpenStreetMap's outline (way 766595998) except that the north-east wing runs about 7 m further. The vault's
height, 65 feet (19.8 m), is published in a travel article; the blocks come out at 13 m from the entrance photograph,
scaled by their width, which also gives 19 to 20 m for the vault. Five photographs on Flickr: the entrance side, the
north side, the pergola walk and the vault close to. Estimated: the vault's curve and the rake of its north end, the
glazed hall, the pergolas and the north-east wing.

`along` runs north, away from the entrance; `out` runs east; both from the record's pin.
"""
import math


def draw(h):
    s = h.site(0, 13.4751386, 144.7515947)
    b, part = s.box, h.part
    p = []
    west = [(-21.5, -16.6), (-19.6, -11), (-18.2, -5.5), (-16.2, -2.2), (-13, -.7), (-9, -.4), (21.5, -.4), (23.6, -2.6), (23.8, -16.2)]
    east = [(-22.6, 29.4), (-20.4, 23), (-18.8, 16.5), (-16.8, 12.8), (-13, 11.2), (-9, 11), (21.5, 11), (23.6, 13), (23.8, 29)]
    p.append(part(s.ring(west), 0, 13))
    p.append(part(s.ring(east), 0, 13.2))
    # The glazed hall between them, its entrance canopy, and the smaller glass room on its roof.
    p.append(part(b(-11, 25, -.4, 11), 0, 5.6))
    p.append(part(s.ring([(-14.5, -.4), (-17, 5.3), (-14.5, 11), (-9, 11), (-9, -.4)]), 5.6, 6.6))
    p.append(part(b(4, 21, .6, 10), 5.6, 9.6))
    p.append(part(b(9, 13, 3.4, 7.2), 9.6, 11.4))
    # The vault: two thin sides that lean together to a ridge, each step reaching further north than the one below.
    z0, z1, mid, half, n = 7, 19.8, 5.3, 5.9, 9
    def w(t):      # half the width at a share t of the height: a pointed arch
        return half * (math.sqrt(max(0, 1.5625 - t * t * 1.5525)) - .1) / 1.15
    for i in range(n):
        t, u = i / n, (i + 1) / n
        lo, hi = z0 + (z1 - z0) * t, z0 + (z1 - z0) * u
        a0, a1 = -9.5 + 1.2 * u, 22.5 + 7.5 * u ** .8
        outer, inner = w(t), max(w(u) - .5, 0)
        if i == n - 1:      # the ridge, in three narrowing courses
            for k, half_width in enumerate((outer, outer * .68, outer * .34)):
                p.append(part(b(a0, a1 + .5 * k, mid - half_width, mid + half_width), lo + (hi - lo) * k / 3, lo + (hi - lo) * (k + 1) / 3))
        else:
            p.append(part(b(a0, a1, mid - outer, mid - inner), lo, hi))
            p.append(part(b(a0, a1, mid + inner, mid + outer), lo, hi))
    # The low rooms at the north end of the west block, and the north-east wing.
    p.append(part(b(23.8, 30, -14.6, -.4), 0, 5))
    p.append(part(s.ring([(23.8, 13), (57, 13), (59, 17), (61, 23), (62.4, 28.6), (23.8, 28.6)]), 0, 7.6))
    p.append(part(s.ring([(57.6, 14), (59, 17), (61, 23), (62.4, 28.6), (61.4, 28.6), (60, 23), (58, 17.2)]), 7.6, 8.8))
    # The pergola walk: a flat roof each side, and the ribs that stand along it.
    for o0, o1, r in ((-.2, 3.2, 3.2), (9.8, 13, 9)):
        p.append(part(b(25, 54, o0, o1), 3.5, 4.1))
        for i in range(6):
            a = 28.4 + 4.9 * i
            p.append(part(b(a, a + .7, r, r + .8), 0, 6.2))
    outline = [s.ring(west[:6] + [(-14.5, -.4), (-17, 5.3), (-14.5, 11)] + east[5:2:-1] + east[2::-1] +
                      [(62.4, 28.6), (61, 23), (59, 17), (57, 13), (54, 13), (54, -.2), (30, -.2), (30, -14.6), (23.8, -14.6), (23.8, -16.2)])]
    # The entrance side: the pointed arch between the two white blocks.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '####...####',
            '####...####',
            '####...####',
            '###########',
            '####.#.####',
            '####.#.####']
    return {'o': outline, 'p': p, 'v': 8, 'g': mark}
