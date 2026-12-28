"""Musee Lorrain, Nancy: the palace of the dukes of Lorraine, a long range with a very steep roof bending along the Grande Rue, with a
return at each end, a stair tower with a lantern on the garden side and a low range on the garden's east edge; and, across a yard on
the north, the Cordeliers church with its eight-sided round chapel and the convent's cloister. These are the first two of the three
groups the museum's own site names. The third, the Palais du Gouvernement on the east, is a separate building and is not drawn.

Measured: the plan, OpenStreetMap's and IGN's outlines, corrected on IGN's aerial; every height, from IGN's LiDAR HD surface, counted
from the level of the Grande Rue. Palace: ridge 20 m, eaves 9.5 to 14; tower walls 15.7, lantern 26.3; south return 11.8 and 16.4;
north return 14.2 and 18. Church: ridge 20, eaves 13.3; round chapel 11.2, dome 16.4, lantern 21.8. Cloister 9 to 15.6. Low range 9.7.
Seen: the garden side and an old photograph of the Grande Rue front (Ministry of Culture), the south return (Panoramax, August 2026).
Estimated: the height of the small tiled block at the south end of the low range (4.5 m; trees hid it from the survey), the curve of the
tower's roof, and how much of the old convent the museum holds: only the four sides of the cloister are drawn.
The museum is closed for works and the garden is a building site: the palace stands, and the site huts are left out. The carved gateway,
balconies, roof crest, dormers and buttresses are left out.

Each group has its own frame, named after it below: `along` runs with its long side, `out` to the right of it.
"""


def draw(h):
    LA, LO = 48.6976, 6.1798
    P, Q, E, C = (h.site(x, LA, LO) for x in (152, 137, 154, 65))      # palace north part, south part, low range, church
    R = h.site(66.3, 48.6969, 6.18028)                                  # south return
    part = h.part

    def rect(s, a0, a1, o0, o1):
        return s.box(a0, a1, o0, o1)

    def slope(ring, eave, ridge, down):
        q = part(ring, eave, ridge, ridge - eave, 'skillion')
        q[5] = down % 360
        return q

    def join(*pts):      # corners given in different frames
        r = [s.at(a, o) for s, a, o in pts]
        return r + [r[0]]

    def miter(p, q):     # where the line out = p in frame P meets out = q in frame Q, as along in P
        a, b = Q.of(P.at(0, p)), Q.of(P.at(100, p))
        return 100 * (q - a[1]) / (b[1] - a[1])

    mr, ms, mc = miter(48, 55.6), miter(53.6, 61.2), miter(44, 50.6)
    p = [  # palace, north part along the Grande Rue
         part(join((P, -11.8, 48), (P, mr, 48), (P, ms, 53.6), (P, -11.8, 53.7)), 0, 9.5),
         part(join((P, -11.7, 39.2), (P, 28.4, 39.2), (P, 28.4, 44), (P, mc, 44), (P, mr, 48), (P, -11.7, 48)), 0, 10.5),
         part(rect(P, -11.7, 28.4, 39.2, 45), 10.5, 14.2),
         slope(join((P, -11.8, 52.8), (P, -6, 48), (P, mr, 48), (P, ms, 53.6), (P, ms - 1, 53)), 9.5, 20, 242),
         slope(rect(P, -6, 28.4, 39.2, 48), 14.2, 20, 62),
         slope(join((P, 28.4, 44), (P, mc, 44), (P, mr, 48), (P, 28.4, 48)), 10.5, 20, 62),
         slope(join((P, -11.8, 44), (P, -6, 48), (P, -11.8, 52.8)), 9.5, 20, 332),
         # north return
         part(rect(P, -11.7, -1.5, 24.6, 39.2), 0, 14.2),
         slope(join((P, -11.7, 24.6), (P, -6.6, 28.6), (P, -6.6, 46), (P, -11.7, 46)), 14.2, 18, 332),
         slope(join((P, -1.5, 24.6), (P, -1.5, 41), (P, -6.6, 46), (P, -6.6, 28.6)), 14.2, 18, 152),
         slope(join((P, -11.7, 24.6), (P, -1.5, 24.6), (P, -6.6, 28.6)), 14.2, 18, 62),
         # projection on the court
         part(rect(P, 18.5, 28.4, 36.6, 39.2), 0, 14.2),
         slope(join((P, 18.5, 36.6), (P, 23.5, 41), (P, 23.5, 46.5), (P, 18.5, 40)), 14.2, 19.3, 332),
         slope(join((P, 28.4, 36.6), (P, 28.4, 40), (P, 23.5, 46.5), (P, 23.5, 41)), 14.2, 19.3, 152),
         slope(join((P, 18.5, 36.6), (P, 28.4, 36.6), (P, 23.5, 41)), 14.2, 19.3, 62),
         # stair tower
         part(Q.box(24, 33, 43.2, 50.7), 0, 15.7),
         part(Q.box(24, 33, 43.2, 50.7), 15.7, 21.5, 5.8, 'pyramidal'),
         part(Q.circle(28.5, 47, 1.6, 8), 18, 25),
         part(Q.circle(28.5, 47, 1.6, 8), 25, 26.3, 1.3, 'pyramidal')]
    # palace, south part, to where its high roof ends
    a, b = Q.of(P.at(mr, 48))[0], Q.of(P.at(ms, 53.6))[0]
    c = Q.of(P.at(mc, 44))[0]
    south = 79.5
    p += [part(Q.ring([(c, 50.6), (south - 1.5, 50.6), (south, 55.6), (south + 1.5, 61.2), (b, 61.2), (a, 55.6)]), 0, 9.6),
          slope(Q.ring([(c, 50.6), (south - 1.5, 50.6), (south, 55.6), (a, 55.6)]), 10.4, 20, 47),
          slope(Q.ring([(a, 55.6), (south, 55.6), (south + 1.5, 61.2), (b, 61.2)]), 9.6, 20, 227),
          # south return
          part(R.ring([(-32.4, 9), (-22, 4.9), (0.9, 4.8), (0.9, 18.2), (-28.7, 18.2)]), 0, 11.8),
          slope(R.ring([(-23, 4.9), (0.9, 4.8), (-3.8, 11.3), (-24.5, 11.3)]), 11.8, 16.4, 336.3),
          slope(R.ring([(-24.5, 11.3), (-3.8, 11.3), (0.9, 18.2), (-28.7, 18.2)]), 11.8, 16.4, 156.3),
          slope(R.ring([(0.9, 4.8), (0.9, 18.2), (-3.8, 11.3)]), 11.8, 16.4, 66.3),
          slope(R.ring([(-31.8, 8.4), (-24.5, 11.3), (-28.7, 18.2)]), 11.8, 16.4, 250),
          part(R.box(-4.2, 0.8, -0.8, 4.8), 0, 12.4, 1.8, 'hipped'),
          # low range on the garden's east edge
          part(E.ring([(-10.1, 1), (5.8, -0.3), (31, 0), (31, 8), (-10.1, 8.1)]), 0, 7.9),
          part(E.ring([(-10.1, 0.6), (31, 0), (31, 8), (-10.1, 8.1)]), 7.9, 9.7, 1.8, 'hipped'),
          part(E.box(31, 41.7, 0.4, 7.6), 0, 4.6),
          part(E.ring([(41.7, 0.6), (76, 1.4), (76, 8.5), (41.7, 7.6)]), 0, 6.6),
          part(E.ring([(41.7, 0.6), (76, 1.4), (76, 8.5), (41.7, 7.6)]), 6.6, 8.3, 1.7, 'hipped'),
          part(E.box(76, 80.1, 1.7, 15.2), 0, 4.5),
          # church: nave and choir, hipped at the east end
          part(C.ring([(-50.1, -33.5), (14.8, -31.4), (16, -22), (4, -20.4), (-50.1, -20.6)]), 0, 13.3),
          slope(C.ring([(-50.1, -33.5), (14.8, -31.4), (9.5, -26.7), (-50.1, -26.7)]), 13.3, 20, 335),
          slope(C.ring([(-50.1, -26.7), (9.5, -26.7), (16, -22), (4, -20.4), (-50.1, -20.6)]), 13.3, 20, 155),
          slope(C.ring([(14.8, -31.4), (16, -22), (9.5, -26.7)]), 13.3, 20, 65),
          part(C.ring([(14.8, -30.4), (29.1, -32), (30.3, -24.5), (16, -22)]), 0, 8.8),
          part(C.ring([(14.8, -30.4), (29.1, -32), (30.3, -24.5), (16, -22)]), 8.8, 10.7, 1.9, 'hipped')]
    chapel = C.ring([(7.2 + 7.6 * x, -37.9 + 7.4 * y) for x, y in
                     ((.924, .383), (.383, .924), (-.383, .924), (-.924, .383), (-.924, -.383), (-.383, -.924), (.383, -.924), (.924, -.383))])
    p += [part(chapel, 0, 11.2), part(chapel, 11.2, 16.4, 5.2, 'dome'),
          part(C.circle(7.2, -37.9, 2, 8), 15, 21.8, 1.2, 'dome'),
          # cloister
          part(C.box(-9.7, -0.6, -60.2, -33), 0, 11),
          slope(C.box(-9.7, -5.3, -60.2, -31), 11, 15.7, 245),
          slope(C.box(-5.3, -0.6, -60.2, -31), 11, 15.7, 65),
          part(C.box(-33.2, -23.4, -58.4, -33.4), 0, 8.8),
          slope(C.box(-33.2, -28, -58.4, -33.4), 8.8, 10.7, 245),
          slope(C.box(-28, -23.4, -58.4, -33.4), 8.8, 10.7, 65),
          part(C.box(-23.4, -9.7, -37.4, -33.4), 0, 11.1),
          part(C.box(-23.4, -9.7, -60.2, -57), 0, 8.2)]
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '########.##',
            '###########',
            '####...####',
            '#.##.#.#.#.',
            '####...####',
            '.#.#.#.#.#.',
            '.#.#.#.####']
    palace = join((P, -11.8, 53.7), (P, -11.7, 24.6), (P, -1.5, 24.6), (P, -1.5, 39.2), (P, 18.5, 39.2), (P, 18.5, 36.6), (P, 28.4, 36.6), (P, 28.4, 44),
                  (Q, 24, 50.6), (Q, 24, 43.2), (Q, 33, 43.2), (Q, 33, 50.6), (Q, south - 1.5, 50.6), (R, -22, 4.9), (R, -4.2, 4.8),
                  (R, -4.2, -0.8), (R, 0.8, -0.8), (R, 0.9, 18.2), (R, -28.7, 18.2), (Q, b, 61.2))
    low = E.ring([(-10.1, 1), (5.8, -0.3), (31, 0), (76, 1.4), (80.1, 1.7), (80.1, 15.2), (76, 15.2), (76, 8.5), (41.7, 7.6), (-10.1, 8.1)])
    church = C.ring([(-50.1, -20.6), (-50.1, -33.5), (-33.2, -33.5), (-33.2, -58.4), (-23.4, -58.4), (-23.4, -60.2), (-0.6, -60.2), (-0.6, -34),
                     (0.2, -40.7), (4.3, -44.7), (10.1, -44.7), (14.2, -40.7), (14.2, -35), (11, -31.4), (14.8, -31.4), (29.1, -32), (30.3, -24.5), (4, -20.4)])
    # Over the garden to the stair tower and the long roof, the church on the right.
    return {'o': [palace, low, church], 'p': p, 'v': 265, 'g': mark}
