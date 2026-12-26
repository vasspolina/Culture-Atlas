"""Virasat-e-Khalsa (Khalsa Heritage Complex), Anandpur Sahib, Punjab (Moshe Safdie; opened 2011).

Two groups of sandstone buildings on either side of a ravine with pools, joined by an arched footbridge. East: a flower of
five round towers cut off on a slant, a leaf-shaped drum on the water (the Boat Building), and a crescent of galleries whose
roofs sweep up to the outside, with a tall horn at its south end. West: a long skylit block, a short wing and a round auditorium.

Sources: OpenStreetMap way 682416277 for the eastern group (its corners are used for the towers and galleries); the bridge
and the western group are not mapped and are traced from an Esri World Imagery view from above, moved about 5 m west and
4 m north, the amount by which that view differs from the mapped eastern group; four photographs on safdiearchitects.com (an aerial
from the north, the towers from the northern pool, the entrance side, the view from the south-west). Published: the bridge
is about 165 m (540 ft) long. No height is published: all are estimated from the photographs, scaled from the towers' width of
13 m. Everything is measured from the pools, because the map's ground is flat; the western group and the galleries
stand on higher ground, so their walls are drawn taller than they are. The middle pavilion under the bridge is simplified.
`along` runs north and `out` runs east from a point between the two groups; the helper R takes (east, north).
"""
import math


def draw(h):
    s = h.site(0, 31.2336, 76.5065)
    part = h.part
    p = []

    def R(pts):
        return s.ring([(n, e) for e, n in pts])

    def C(e, n, r, k=28):
        return s.circle(n, e, r, k)

    def slope(ring, base, low, high, falls):
        p.append([[ring], base, high, high - low, 'skillion', falls % 360, 0])

    def E(*q):          # the enlarged aerial view of the eastern group
        return [((560 + x / 4 - 450) * 0.44444 - 5, (230 - y / 4) * 0.44444 + 4) for x, y in q]

    def W(*q):          # and of the western
        return [((100 + x / 3 - 450) * 0.44444 - 5, (110 - y / 3) * 0.44444 + 3) for x, y in q]

    # The flower: five towers, each highest on its outer side, round a lower drum.
    fe, fn = 93.5, 60.5
    for e, n, r, top in ((76.0, 55.8, 6.4, 36), (79.0, 68.0, 6.4, 39), (91.3, 74.3, 6.6, 41), (104.3, 71.3, 6.5, 40), (108.6, 61.2, 6.3, 38)):
        slope(C(e, n, r), 0, top - 13, top, math.degrees(math.atan2(fe - e, fn - n)))
    p.append(part(C(fe, fn, 9.5), 0, 25))
    # The leaf-shaped drum on the water, and the triangular court behind it.
    p.append(part(R(E((205, 880), (215, 830), (245, 775), (310, 705), (390, 668), (450, 662), (495, 670), (522, 705), (518, 760), (475, 825),
                      (395, 880), (340, 897), (285, 898))), 0, 19))
    p.append(part(R(E((495, 480), (700, 590), (500, 668))), 0, 12))
    # The entrance building between the flower and the crescent.
    p.append(part(R([(91.1, 42), (99.6, 40.7), (99, 33), (118, 40), (120.9, 45.7), (109.4, 55.8), (100, 53)]), 0, 15))
    # The crescent: the terraces that step down to the water, then the long arcaded band.
    inner = [(120.6, 45.7), (127.5, 37.5), (132.8, 28.4), (136.3, 20), (137.8, 11.8), (138.3, 3.5), (137.2, -4.9), (134.6, -12), (130.6, -18.2),
             (125.6, -25), (119.4, -31.6), (111.5, -38.8), (101.7, -44.9), (89.4, -48.5)]
    ce, cn = 101.0, 6.0
    def off(q, d):
        l = math.hypot(q[0] - ce, q[1] - cn)
        return (q[0] + (q[0] - ce) / l * d, q[1] + (q[1] - cn) / l * d)
    low = inner[5:]
    for d0, d1, top in ((0, -6, 17), (-6, -12, 11), (-12, -18, 5)):
        p.append(part(R([off(q, d0) for q in low] + [off(q, d1) for q in reversed(low)]), 0, top))
    band = [off(q, 9) for q in inner[:-2]]
    p.append(part(R(inner[:-1] + [(103.4, -54.5)] + list(reversed(band))), 0, 24))
    p.append(part(R([(90.6, -55), (103.4, -54), (101.7, -44.9), (91, -47)]), 0, 21))
    # Its galleries: each roof falls inwards from a high outer wall. Two are narrow and come to a point.
    def gallery(outer, inn, lowz, highz):
        mo = [sum(q[j] for q in outer) / len(outer) for j in (0, 1)]
        mi = [sum(q[j] for q in inn) / len(inn) for j in (0, 1)]
        slope(R(outer + inn), 0, lowz, highz, math.degrees(math.atan2(mi[0] - mo[0], mi[1] - mo[1])))
    gallery([(143.7, 51.5)], [(137.1, 40.6), (131, 38), (126, 43), (120.9, 45.7)], 22, 37)
    gallery([(150.7, 39), (157.4, 21.6)], [(146.8, 17), (138.5, 14), (133.5, 30), (141.3, 34.4)], 24, 33)
    gallery([(156.8, 12.5), (157.2, 3.9), (157, -5.7)], [(146.9, -6.9), (138.5, -5), (138.5, 11), (147.3, 12)], 24, 33)
    gallery([(154.6, -15.9), (148.7, -33.8)], [(144.5, -30.7), (133.5, -22), (138, -10), (145.5, -12.5)], 24, 33)
    gallery([(145.5, -43.8)], [(137.3, -42), (128, -34), (133, -25), (144.5, -30.7)], 22, 37)
    # The horn: a round tower cut on a steep slant.
    slope(C(120.6, -50.4, 8.4), 0, 20, 37, 315)
    # The bridge, 165 m, from the western court to the flower: a deck on arches, and the covered walk along its north side.
    b0, b1 = (-79.5, -14.0), (82.0, 44.4)
    L = math.hypot(b1[0] - b0[0], b1[1] - b0[1])
    u = ((b1[0] - b0[0]) / L, (b1[1] - b0[1]) / L)
    def B(t0, t1, w0, w1):
        return R([(b0[0] + u[0] * t - u[1] * w, b0[1] + u[1] * t + u[0] * w) for t, w in ((t0, w0), (t1, w0), (t1, w1), (t0, w1))])
    p.append(part(B(0, L, -3.6, 3.6), 8.6, 10.5))
    p.append(part(B(2, L, 0.2, 3.8), 13.0, 13.6))
    for i in range(12):
        t = 3 + i * (L - 6) / 11
        p.append(part(B(t - 0.3, t + 0.3, 3.0, 3.6), 10.5, 13.0))
    arches = ((8, 40), (68, 106), (114, 152))
    for t0, t1 in arches:
        d = t1 - t0
        for z0, z1, f in ((0, 3, 0.02), (3, 5.5, 0.07), (5.5, 7.3, 0.15), (7.3, 8.6, 0.27)):
            p.append(part(B(t0 - 1.6, t0 + d * f + 0.6, -3.4, 3.4), z0, z1))
            p.append(part(B(t1 - d * f - 0.6, t1 + 1.6, -3.4, 3.4), z0, z1))
    # The round pavilion the bridge passes over, with its small tower.
    p.append(part(R(W((925, 525), (870, 370), (1035, 310), (1050, 350), (1035, 430), (990, 490))), 0, 6.5))
    p.append(part(R(W((870, 325), (862, 285), (880, 245), (920, 225), (960, 230), (990, 255), (1000, 285))), 0, 9.5))
    p.append(part(B(62, 66, 3.8, 8), 0, 17))
    # The western group: the long block with its row of skylights and the flat walk beside them, and the short wing.
    p.append(part(R(W((70, 135), (160, 100), (318, 590), (240, 765), (200, 600))), 0, 15))
    for i in range(11):
        x, y = 70 + i * 12.8, 155 + i * 42.5
        p.append(part(R(W((x, y), (x + 68, y - 21), (x + 76, y + 5), (x + 8, y + 26))), 15, 16.8))
    p.append(part(R(W((318, 590), (360, 615), (485, 583), (522, 690), (290, 772), (240, 765))), 0, 14))
    p.append(part(R(W((305, 495), (540, 430), (560, 470), (500, 580), (345, 600))), 0, 10.5))
    # The auditorium: a round room under one tilted roof, with a small round tower.
    slope(R(W((285, 225), (300, 180), (340, 145), (390, 130), (440, 145), (480, 185), (500, 235), (485, 295), (430, 290), (375, 305), (335, 345), (300, 290))),
          0, 14, 20, 75)
    e, n = W((447, 124))[0]
    p.append(part(C(e, n, 4.2, 20), 0, 17))
    p.append(part(R(W((215, 210), (270, 195), (310, 315), (240, 330))), 0, 10.5))
    # The ground: the mapped eastern group, the bridge and the western group.
    east = [(72.5, 36), (71, 16.6), (67.9, 7.4), (79.8, -22.8), (80.1, -30.4), (90.6, -55), (111.5, -52.2), (114.5, -58.8), (121.9, -60.1), (128.5, -50.5),
            (130.1, -40.7), (145.5, -43.8), (148.7, -33.8), (154.6, -15.9), (157, -5.7), (156.6, 12.5), (157.4, 21.6), (150.7, 39), (143.7, 51.5),
            (120.9, 45.7), (115.1, 63.9), (110.8, 73.2), (101.2, 78), (91.8, 81.2), (79.4, 74.6), (69.8, 55.2), (72.5, 44)]
    west = W((70, 135), (160, 100), (215, 200), (285, 180), (390, 128), (480, 100), (500, 235), (470, 300), (335, 345), (265, 360), (305, 495), (540, 430), (560, 470),
             (522, 690), (290, 772), (240, 765), (200, 600))
    mark = ['.#.......#.',
            '.##.#...##.',
            '#####..###.',
            '#####..###.',
            '#####.####.',
            '###########',
            '###########',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.....#']
    # Seen from the south-west across the pools, as in the architect's photograph: bridge and towers left, crescent right.
    ground = east + [(-79.5, -9.5)] + west[11::-1] + west[:11:-1]      # one ring, joined along the bridge
    return {'o': [R(ground)], 'p': p, 'v': 40, 'g': mark}
