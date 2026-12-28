"""Castello Bufalini, San Giustino (Umbria): a brick and stone fortress in a dry moat, four ranges round a court. The front has a tall square tower at the
right end, a lower corner tower at the left, both widened on corbels, an open loggia of six arches between them on the first floor and a bell tower
rising through its roof; two lower bastions close the back.

Measured: the plan, from Tuscany's open data, which reaches over the border (building survey of 1996 and the 20 cm aerial of 2022).
Heights, from the moat's grass: no survey of them is open. They come from two drone photographs whose cameras were fitted to that plan (they agree within
about 1 m, and the shadows of the 2025 satellite picture give the same 16 and 20 m): great tower eaves 19.6, top 22.4; corner tower 16.9; loggia floor 10.9,
eaves 17.3, ridge 19.3; bell tower eaves 29.6; left range 15.5 to 17.9; back range 12.9 to 15.6; back pavilion 16.4 to 18.8.
Estimated: the outer eaves at the back, the inside of the loggia (open to the court on its left half), the roof over the small block behind the great
tower. The corbels are drawn as one step, the arches square. Left out: the bridge, the gatehouse beyond the moat and the battered foot of the walls.

`along` runs north-north-east (bearing 32), `out` towards the front.
"""


def draw(h):
    s = h.site(32, 43.549497, 12.176563)
    r, part = s.ring, h.part

    def lean(ring, base, high, low, falls):
        q = part(r(ring), base, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    UP, DOWN, FRONT, BACK = 32, 212, 122, 302
    p = []
    # front range: closed below, the loggia above, one roof
    f = lambda a: 20.2 + (a + 10) * .055                     # its front wall
    c = lambda a: 8.1 + (a + 6.3) * .02                      # its court wall
    band = lambda a0, a1, d0, d1: r([(a0, f(a0) - d0), (a1, f(a1) - d0), (a1, f(a1) - d1), (a0, f(a0) - d1)])
    L0, L1, E = -10.2, 9.4, 17.3
    p += [part(r([(-20, f(-14)), (13.4, f(13.4)), (13.4, c(13.4)), (-20, c(-20))]), 0, 10.9),
          part(r([(-20, f(-14)), (L0, f(L0)), (L0, c(L0)), (-20, c(-20))]), 10.9, E),
          part(r([(L1, f(L1)), (13.4, f(13.4)), (13.4, c(13.4)), (L1, c(L1))]), 10.9, E),
          part(r([(-.5, 15.4), (L1, 15.8), (L1, c(L1)), (-.5, c(-.5))]), 10.9, E),
          part(band(L0, L1, 0, .35), 10.9, 12.1), part(band(L0, L1, 0, .5), 16.4, E),
          part(r([(L0, c(L0)), (-.5, c(-.5)), (-.5, 8.7), (L0, 8.6)]), 16.4, E)]
    w = (L1 - L0) / 6
    p += [part(band(L0 + i * w - .2, L0 + i * w + .2, 0, .45), 12.1, 16.4) for i in range(1, 6)]
    p += [part(r([(a - .2, 8.2), (a + .2, 8.2), (a + .2, 8.6), (a - .2, 8.6)]), 10.9, 16.4) for a in (-7.4, -4)]
    p += [lean([(-20, 14.7), (13.4, 14.7), (13.4, f(13.4) + .9), (-20, f(-14) + .7)], E, 19.3, E, FRONT),
          lean([(-14.6, 14.7), (13.4, 14.7), (13.4, 7.9), (-14.6, 7.5)], E, 19.3, E, BACK)]
    # corner tower, on corbels
    p += [part(r([(-26.5, 12.7), (-25.6, 21), (-19.7, 20.8), (-19.7, 12)]), 0, 7.8),
          part(r([(-27, 12.3), (-26.1, 21.5), (-19.3, 21.3), (-19.3, 12)]), 7.8, 9.8),
          part(r([(-27.5, 11.8), (-26.5, 22), (-18.9, 21.7), (-18.9, 11.8)]), 9.8, 16.9),
          part(r([(-28.2, 11.3), (-27.2, 22.8), (-18.4, 22.4), (-18.4, 11.3)]), 16.9, 19, 2.1, 'hipped')]
    # great tower, on corbels, with the small block behind it
    p += [part(r([(13.4, 21.9), (23.8, 21), (22.9, 11.8), (13.4, 11.8)]), 0, 14.5),
          part(r([(13.2, 22.6), (24.4, 21.4), (23.5, 11.4), (13.2, 11.4)]), 14.5, 16.4),
          part(r([(13, 23.2), (25, 21.9), (24.1, 11), (13, 11)]), 16.4, 19.6),
          part(r([(12.3, 24.1), (25.9, 22.6), (24.9, 10.3), (12.3, 10.3)]), 19.6, 22.4, 2.8, 'pyramidal'),
          part(r([(13.4, 11.8), (23.3, 11.8), (23, 6.3), (13.4, 6.3)]), 0, 14.6),
          lean([(12.8, 11.4), (23.8, 11.4), (23.4, 5.9), (12.8, 5.9)], 14.6, 16.9, 14.6, UP)]
    # bell tower
    a0, a1, o0, o1 = -15, -11.3, 13.2, 16.8
    p += [part(s.box(a0, a1, o0, o1), E, 24.8), part(s.box(a0, a1, o0, o1), 28.4, 29.6)]
    p += [part(s.box(a, a + 1, o, o + 1), 24.8, 28.4) for a in (a0, a1 - 1) for o in (o0, o1 - 1)]
    p += [part(s.box(a0 - .5, a1 + .5, o0 - .5, o1 + .5), 29.6, 31.2, 1.6, 'pyramidal')]
    # left range, higher than the back
    p += [part(r([(-23.9, 12), (-23.2, -8.5), (-6.7, -8.5), (-6.4, 8.1), (-14.5, 8.1), (-14.5, 12)]), 0, 15.3),
          lean([(-14.7, 7.7), (-14.7, -8.7), (-23.8, -8.7), (-24.5, 7.7)], 15.3, 17.9, 15.3, DOWN),
          lean([(-14.7, 7.7), (-14.7, -8.7), (-6.1, -8.7), (-5.8, 7.7)], 15.3, 17.9, 15.3, UP),
          lean([(-14.7, 12), (-14.7, 7.7), (-24.4, 7.7), (-24.5, 12)], 15.3, 17.4, 15.3, DOWN)]
    # back range and right range
    p += [part(r([(-23.2, -8.5), (-23.1, -20.1), (11.3, -22.1), (17.4, -22), (17.4, 6.5), (7.8, 8.4), (8.6, -8.2)]), 0, 12.9),
          lean([(-23.4, -13.2), (12.5, -14.8), (12.5, -22.7), (-23.4, -20.6)], 12.9, 15.6, 12.9, BACK),
          lean([(-23.4, -13.2), (12.5, -14.8), (8, -7.8), (-23.4, -6.7)], 12.9, 15.6, 12.9, FRONT),
          lean([(12.6, 7.7), (12.6, -14.8), (8, -7.8), (7.3, 7.7)], 12.9, 15.6, 12.9, DOWN),
          lean([(12.6, 7), (12.6, -14.8), (17.9, -14.8), (17.9, 7)], 12.9, 15.6, 13.6, UP)]
    # the gallery along the right side, on corbels
    p += [part(s.box(17.4, 18.1, -16, 6.3), 0, 7.5), part(s.box(17.4, 19, -16, 6.3), 7.5, 12),
          lean([(17.4, 6.3), (17.4, -16), (19.5, -16), (19.5, 6.3)], 12, 12.7, 12, UP)]
    # back pavilion and the two bastions
    p += [part(s.box(8.6, 16.8, -20.6, -10.5), 12.9, 16.4), part(s.box(7.9, 17.5, -21.3, -9.8), 16.4, 18.8, 2.4, 'pyramidal'),
          part(r([(11.3, -20), (12.9, -26.6), (21.2, -23.9), (22.3, -15.9), (17, -16)]), 0, 12.3),
          lean([(17.2, -21), (20.9, -20.4), (22.8, -15.6), (17.2, -15.5)], 12.3, 13.7, 12.3, UP),
          lean([(10.7, -21), (17.2, -21), (20.9, -20.4), (21.6, -24.3), (12.7, -27.2)], 12.3, 13.7, 12.3, BACK),
          part(r([(-26.6, -12.8), (-25.5, -20.7), (-17.8, -23.4), (-18.1, -19.9), (-22, -12.6)]), 0, 12.9),
          part(r([(-27.3, -12.3), (-26.1, -21.2), (-17.2, -24.2), (-17.4, -12.3)]), 12.9, 14.9, 2, 'hipped')]
    o = [(11.3, -22.1), (12.9, -26.6), (21.2, -23.9), (22.3, -15.9), (19, -16.1), (18.9, 6.3), (23.4, 6.3), (25, 21.9), (13, 23.2), (13.1, 21.3),
         (-14.1, 19.8), (-18.9, 21.7), (-26.5, 22), (-27.6, 11.7), (-23.9, 11.2), (-23.1, -13.1), (-26.6, -12.8), (-25.5, -20.7), (-17.8, -23.4), (-18.1, -20.1)]
    return {'o': [r(o)], 'p': p, 'v': 325,
            'g': ['..##.......',
                  '..##.......',
                  '..##....###',
                  '##.#...####',
                  '###########',
                  '###.#.#.###',
                  '###.#.#.###',
                  '.#########.',
                  '.#########.',
                  '.####.####.',
                  '.####.####.']}
