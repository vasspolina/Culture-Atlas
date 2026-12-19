"""Crystal Bridges Museum of American Art, 600 Museum Way, Bentonville (Moshe Safdie, opened 11 November 2011;
expansion by Safdie Architects, opened 6 June 2026).

Pavilions set in the ravine of Crystal Spring around ponds formed by damming it. Two bridge buildings span the middle
pond: the north one a gallery, the south one the restaurant Eleven. Each is a glass box on concrete piers under a
copper hull-shaped roof, highest in the middle, between tall concrete abutments. Galleries with curved copper roofs run
along the west bank; on the east bank are a fan-shaped wing round the pond and a lens-shaped wing beside Eleven. A long
curved wing runs south past the lower pond, with the entrance court above it, and a pavilion with a curved roof stands
in the lower pond. The 2026 expansion is downstream, to the north: a skylit special-exhibitions gallery on the east bank
(white north-light sawtooth roof), blocks at the north-west and north-east corners, and the curved Bridge Gallery across
the upper pond, with a half-round cafe at its middle. The circular events plaza on the upper pond is a deck, not drawn.

Sources: the record of the building in OpenStreetMap (relation 8240824, named for the museum: an outer ring and the two
ponds as holes, which include the expansion); Esri World Imagery at zoom 19, which lines up with that outline and was
taken while the expansion's roofs were finished and its north grounds were still earthworks; photographs on Wikimedia
Commons ("Crystal Bridges Museum of American Art--2012-04-12.jpg" and its B and C views, "Crystal Bridges Art Museum,
2012.jpg", "Crystal Bridges Museum, Bentonville, Arkansas, October 2012.jpg", "Crystal Bridges Museum of American Art
May 2017 03.jpg"); Architectural Record and the museum on the expansion (114,000 sq ft, north of the original, a
pond-spanning Bridge Gallery with a cafe at its midpoint, a north-lit gallery). Published: the plan, from OpenStreetMap
and the imagery. Estimated from the photographs: every height, in metres above the ponds (the ravine floor). Eleven's
glass is about 6 m tall on a deck 2 m above the water, and its roof crown about 13.5 m up. The galleries are about
9 to 11 m, the lens wing beside Eleven three glazed storeys, about 13 m. The entrance court sits at the top of the
ravine, so from the east the museum looks low.

`along` runs north, down the ravine; `out` runs east. The helper P(e, n) puts a point e metres east and n metres north
of the pin, which stands on the west gallery wing, beside the middle pond.
"""
import math


def draw(h):
    s = h.site(0)
    part = h.part

    def P(e, n):
        return (n, e)

    def poly(pts):
        return s.ring([P(e, n) for e, n in pts])

    def strip(e0, n0, e1, n1, w):
        """A four-sided band w wide along the line from (e0, n0) to (e1, n1)."""
        L = math.hypot(e1 - e0, n1 - n0)
        ue, un = (e1 - e0) / L, (n1 - n0) / L
        pe, pn = -un * w / 2, ue * w / 2
        return poly([(e0 + pe, n0 + pn), (e1 + pe, n1 + pn), (e1 - pe, n1 - pn), (e0 - pe, n0 - pn)])

    def hull(e0, n0, e1, n1, w, k=4, m=28):
        """A rounded oblong round the line from (e0, n0) to (e1, n1), w wide: the plan of a hull roof."""
        L = math.hypot(e1 - e0, n1 - n0)
        ue, un = (e1 - e0) / L, (n1 - n0) / L
        ce, cn = (e0 + e1) / 2, (n0 + n1) / 2
        pts = []
        for i in range(m):
            t = 2 * math.pi * i / m
            c, d = math.cos(t), math.sin(t)
            a = L / 2 * math.copysign(abs(c) ** (2 / k), c)
            b = w / 2 * math.copysign(abs(d) ** (2 / k), d)
            pts.append((ce + a * ue - b * un, cn + a * un + b * ue))
        return poly(pts)

    def sector(ce, cn, r0, r1, b0, b1):
        """A piece of ring about (ce, cn) between radii r0 and r1, from compass bearing b0 to b1."""
        return s.arc(cn, ce, r0, r1, b0, b1, 16)

    p = []
    # The two bridges over the middle pond: a glass box on a deck 2 m above the water, under a copper hull that closes
    # toward its ends and its middle line, between concrete abutments.
    for (e0, n0, e1, n1, w, crown) in ((9, -53, 50, -56, 15, 13.5),      # Eleven, the restaurant bridge (south)
                                       (11, 44.5, 68, 41, 19, 14.0)):    # the gallery bridge (north)
        p.append(part(strip(e0, n0, e1, n1, w - 2.5), 2, 8.5))
        p.append(part(hull(e0 - 1, n0, e1 + 1, n1, w), 8.5, crown, crown - 8.5, 'dome'))
    p.append(part(poly([(0, -45), (9, -46), (9, -60), (0, -59)]), 0, 12))
    p.append(part(poly([(50, -48), (57, -48.5), (57, -63), (50, -63)]), 0, 12))
    p.append(part(poly([(3, 37), (11, 36), (11, 55), (3, 55)]), 0, 12))
    p.append(part(poly([(67, 30), (74, 30), (74, 54), (67, 54)]), 0, 12))

    # The west bank: gallery wings under curved copper roofs, each a barrel along the bank.
    west_mid = [(-12, -40), (9, -40), (9, 32), (-10, 32), (-12, 10)]
    p.append(part(poly(west_mid), 0, 8.5))
    p.append(part(poly(west_mid), 8.5, 11, 2.5, 'round'))
    p.append(part(poly([(-10, -40), (0, -40), (0, -46), (-10, -46)]), 0, 8))
    p.append(part(poly([(-12, 32), (3, 32), (3, 56), (-12, 56)]), 0, 8))
    p.append(part(poly([(-15, 55), (12, 55), (14, 63), (-14, 63)]), 0, 9))
    west_north = [(-10, 63), (17, 63), (19, 95), (21, 128), (3, 128), (-4, 124), (-9, 112), (-12, 95)]
    p.append(part(poly(west_north), 0, 8.5))
    p.append(part(poly(west_north), 8.5, 11.5, 3, 'round'))

    # The east bank. The fan-shaped wing round the pond: a piece of ring, its copper roof rising toward the inner edge.
    p.append(part(sector(57, -11, 23, 40, 15, 96), 0, 10))
    p.append(part(sector(57, -11, 25, 34, 18, 93), 10, 12))
    # The lens-shaped wing beside Eleven: three glazed storeys to the pond, its roof drawn in toward the middle.
    lens = [(56, -51), (58, -47), (61, -35), (65, -29), (71, -23), (78, -19), (83, -17.5), (89, -17), (97, -19),
            (97, -25), (93, -33), (88, -41), (80, -47), (72, -52), (63, -53)]
    p.append(part(poly(lens), 0, 13))
    p.append(part(poly([(64, -47), (70, -32), (80, -24), (91, -22), (90, -30), (84, -39), (73, -46)]), 13, 15))
    # Between the lens and the long wing: the terrace by Eleven's east end, over the rooms below it.
    p.append(part(poly([(55, -53), (72, -53), (88, -50), (94, -60), (88, -72), (64, -72), (55, -63)]), 0, 7))
    # The east blocks by the gallery bridge.
    p.append(part(poly([(74, 30), (92, 30), (95, 40), (92, 57), (74, 57)]), 0, 11))
    p.append(part(poly([(81, 37), (89, 37), (89, 55), (81, 55)]), 11, 15))

    # The long curved wing south along the lower pond, under a copper roof, and the entrance court above it to the east.
    long_wing = [(52, -68), (64, -68), (63, -85), (63, -100), (66, -115), (72, -128), (84, -141), (74, -150), (67, -148),
                 (61, -132), (57, -122), (53, -112), (51, -100), (51, -85)]
    p.append(part(poly(long_wing), 0, 9))
    p.append(part(poly([(55, -70), (61, -70), (60, -100), (63, -115), (69, -128), (77, -142), (71, -144), (63, -130),
                        (58, -118), (55, -100)]), 9, 11))
    p.append(part(poly([(64, -72), (100, -78), (97, -100), (85, -105), (76, -111), (68, -113), (63, -100)]), 0, 8))
    # The low walk on the dam round the south end of the lower pond.
    p.append(part(poly([(19, -150), (35, -148), (49, -138), (54, -129), (63, -136), (58, -144), (50, -152), (43, -156),
                        (30, -155), (22, -157)]), 0, 4))
    # The pavilion in the lower pond: glass walls under a curved copper roof, on a landing at its south end.
    p.append(part(poly([(8, -116), (26, -117), (27, -126), (26, -134), (23, -140), (20, -144), (8, -142), (6, -134),
                        (6, -124)]), 1, 8))
    p.append(part(hull(16.5, -114, 16.5, -145, 23), 8, 14, 6, 'dome'))
    p.append(part(poly([(-8, -149), (7, -142), (20, -144), (19, -150), (12, -168), (4, -160)]), 0, 6))

    # The 2026 expansion, to the north. The special-exhibitions gallery on the east bank: a tall box under rows of
    # north-facing skylights (each a slope falling south).
    p.append(part(poly([(72, 58), (96, 58), (99, 123), (77, 123)]), 0, 11))
    for i in range(8):
        n0 = 60 + i * 8
        p.append([[poly([(72.5 + n0 * 0.07 - 4, n0), (96 + (n0 - 58) * 0.045, n0),
                         (96 + (n0 + 7 - 58) * 0.045, n0 + 7), (72.5 + (n0 + 7) * 0.07 - 4, n0 + 7)])], 11, 13.5, 2.5,
                  'skillion', 180, 0])
    # The north-east block and the north-west block (the new north entrance side), flat roofs at two heights.
    p.append(part(poly([(78, 123), (101, 123), (104, 145), (88, 147), (80, 137)]), 0, 13))
    p.append(part(poly([(88, 128), (99, 128), (100, 142), (88, 143)]), 13, 15))
    p.append(part(poly([(3, 128), (21, 128), (21, 150), (4, 150)]), 0, 11))
    p.append(part(poly([(4, 150), (21, 150), (21, 168), (5, 168)]), 0, 13))
    # The Bridge Gallery: a curved glass band across the upper pond under a copper barrel, in three runs, and the
    # half-round cafe that stands out from its middle over the water.
    line = [(20, 141), (40, 140.5), (59, 137.5), (79, 132)]
    for (e0, n0), (e1, n1) in zip(line, line[1:]):
        p.append(part(strip(e0, n0, e1, n1, 13.5), 2, 8))
        p.append(part(strip(e0 - 0.5, n0, e1 + 0.5, n1, 15), 8, 12, 4, 'round'))
    cafe = s.ring([P(44 + 9 * math.cos(t), 131 + 9 * math.sin(t)) for t in [math.pi + math.pi * i / 12 for i in range(13)]])
    p.append(part(cafe, 2, 9, 4, 'dome'))

    rings = [
        # the outer edge
        [(51.8, -60.7), (50.5, -69.9), (49.3, -84.9), (49.8, -95.8), (52.3, -108.4), (56.8, -107.2),
         (59.6, -116.1), (55.0, -117.4), (56.3, -121.0), (54.2, -128.8), (49.3, -137.8), (43.1, -143.1),
         (35.0, -148.0), (25.9, -149.9), (19.4, -149.6), (20.7, -143.9), (23.3, -140.1), (25.6, -135.4),
         (26.9, -130.6), (27.1, -125.9), (27.0, -120.3), (25.8, -116.8), (9.0, -115.3), (7.8, -118.0),
         (5.3, -123.9), (5.0, -128.9), (5.3, -133.1), (5.7, -137.8), (7.5, -142.1), (-1.4, -141.2),
         (-8.6, -149.1), (3.7, -160.4), (12.5, -168.5), (22.7, -157.1), (25.8, -155.0), (29.5, -154.5),
         (31.9, -155.0), (34.4, -156.8), (35.8, -158.9), (43.0, -156.3), (50.0, -151.8), (58.2, -143.7),
         (63.9, -135.7), (65.4, -138.7), (73.6, -150.4), (84.5, -140.8), (78.3, -132.8), (72.5, -123.8),
         (68.1, -113.3), (69.5, -112.9), (76.7, -110.8), (76.1, -108.3), (85.7, -105.3), (85.5, -102.4),
         (97.0, -99.6), (95.8, -91.9), (97.7, -85.0), (100.8, -78.4), (82.1, -75.8), (81.8, -72.5),
         (86.7, -72.0), (86.5, -70.0), (89.9, -67.3), (91.5, -65.0), (92.8, -62.4), (93.6, -58.7),
         (93.6, -54.4), (92.7, -50.0), (90.7, -45.8), (88.6, -43.0), (85.9, -40.0), (82.6, -42.1),
         (81.5, -40.6), (80.9, -39.8), (89.5, -32.2), (94.3, -25.2), (97.1, -17.3), (91.7, -16.6),
         (87.1, -17.0), (88.3, -13.2), (88.6, -8.9), (98.3, -9.0), (96.1, 2.8), (91.2, 12.9), (85.0, 20.4),
         (83.3, 21.5), (83.9, 21.4), (89.9, 33.3), (91.3, 33.1), (93.1, 33.8), (94.5, 35.1), (95.2, 37.0),
         (95.0, 39.0), (94.0, 40.6), (92.3, 41.7), (91.4, 42.5), (101.0, 121.5), (103.1, 122.2), (104.6, 123.6),
         (105.2, 125.8), (104.1, 128.2), (102.2, 129.7), (104.1, 144.9), (87.9, 146.5), (85.1, 146.7),
         (83.3, 137.0), (80.5, 137.2), (80.0, 134.5), (75.0, 136.4), (70.3, 137.9), (61.3, 140.5),
         (51.4, 141.7), (42.4, 142.6), (33.5, 143.1), (31.3, 143.2), (20.2, 142.8), (21.3, 165.4), (5.4, 166.5),
         (4.7, 146.2), (6.7, 146.0), (6.6, 132.6), (-0.2, 115.9), (-3.3, 97.6), (-3.4, 81.7), (-2.0, 69.2),
         (-5.7, 67.9), (-7.1, 66.3), (-7.6, 63.7), (-6.0, 60.3), (0.0, 57.7), (-2.1, 41.7), (-3.3, 32.7),
         (-4.6, 32.6), (-7.3, 24.0), (-10.3, 13.5), (-11.0, 5.0), (-11.1, -4.1), (-10.9, -12.9), (-9.1, -21.6),
         (-6.7, -32.1), (-12.1, -31.5), (-13.1, -39.0), (-13.4, -41.4), (-15.5, -41.2), (-16.1, -47.0),
         (-14.1, -47.2), (-15.0, -54.2), (-11.8, -54.7), (-11.5, -52.8), (5.1, -54.9), (12.4, -57.5),
         (23.9, -60.3), (36.9, -61.0), (46.8, -59.9)],
        # the middle pond, between the two bridges
        [(8.3, 33.0), (11.0, 33.0), (11.1, 24.2), (11.1, 13.4), (11.3, 4.4), (10.8, -4.9), (10.0, -14.0),
         (9.1, -23.0), (8.4, -34.0), (5.5, -33.7), (4.7, -40.8), (6.9, -41.1), (15.3, -40.7), (26.4, -41.0),
         (38.7, -43.5), (48.9, -46.8), (54.1, -47.4), (58.2, -47.7), (59.4, -40.7), (61.3, -35.0),
         (64.8, -29.0), (70.8, -23.3), (78.1, -19.2), (83.2, -17.6), (84.4, -13.4), (85.1, -8.8), (79.3, -8.8),
         (77.6, -2.3), (75.2, 2.3), (73.3, 4.6), (68.5, 7.9), (62.5, 11.1), (66.0, 32.6), (58.4, 32.5),
         (48.9, 32.5), (40.7, 33.2), (35.9, 33.5), (24.5, 35.6), (15.9, 38.1), (9.2, 40.3), (7.9, 40.4)],
        # the upper pond, under the new Bridge Gallery
        [(11.3, 56.3), (18.0, 56.3), (19.9, 56.2), (26.8, 56.2), (38.4, 55.1), (47.5, 53.9), (50.5, 53.5),
         (60.7, 50.7), (67.5, 51.0), (67.6, 53.0), (67.9, 57.3), (68.4, 67.4), (72.6, 103.5), (77.0, 124.3),
         (73.6, 125.8), (62.3, 128.8), (53.7, 130.4), (60.6, 122.7), (58.0, 118.9), (54.7, 116.7),
         (51.2, 115.1), (47.0, 114.8), (43.1, 115.9), (39.8, 118.2), (37.0, 121.8), (36.1, 126.3),
         (44.5, 131.6), (33.5, 132.6), (32.2, 132.5), (22.4, 131.9), (19.1, 100.1), (13.9, 65.3), (12.0, 65.3)]
    ]
    o = [s.ring([P(e, n) for e, n in r]) for r in rings]
    # Its mark: a bridge seen from the pond, a copper hull over glass on piers.
    mark = ['...........',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.']
    # Seen from the south-east, from the entrance side: Eleven and the gallery bridge side-on across the middle pond.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
