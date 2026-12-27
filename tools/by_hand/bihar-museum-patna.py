"""Bihar Museum, Bailey Road, Patna (Maki and Associates with Opolis; opened in stages, 2015 to 2017).

From the architects' plan of every floor on ArchDaily, the photographs there and in World Architecture (the front from across
Bailey Road twice, the grass steps, the rusted-steel slopes over the galleries, the courtyard bridge, the office block
on columns, the children's rotunda) and Esri's aerial picture, on which every roof is placed. OpenStreetMap maps only the
western half; its rotunda, its four small wings and the walkway roof are kept from it. The plan was laid on the
aerial to tell which roofs carry an upper floor. No height is published: all are estimates, scaled from people in the front
photograph (entrance block about 8.5 m, office block 24 m, upper galleries 18 m), good to about 2 m.
Points are read off the aerial, 0.29 m each, from its middle; `along` is east and `out` south.
"""
import math

M = 0.29


def draw(h):
    s = h.site(90, 25.60825, 85.12175)
    p = []

    def P(pts):
        return s.ring([((x - 500) * M, (y - 500) * M) for x, y in pts])

    def add(pts, base, top):
        p.append(h.part(P(pts), base, top))

    def slopes(foot, roof, wall, top, n=4):
        """Stone walls, then rusted-steel slopes that lean in to a smaller flat roof."""
        add(foot, 0, wall)
        for k in range(n):
            t = (k + 0.5) / n
            add([(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(foot, roof)],
                round(wall + (top - wall) * k / n, 2), round(wall + (top - wall) * (k + 1) / n, 2))

    def steps(north, south, n, low, high):
        """Grass steps that climb from the road."""
        def at(line, t):
            return [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(*line)]
        for k in range(n):
            a, b = at((north, south), k / n), at((north, south), (k + 1) / n)
            add(a + b[::-1], 0, round(low + (high - low) * k / (n - 1), 2))

    # The galleries round the triangular court: two lower blocks, three with an upper floor under steep steel slopes.
    slopes([(468, 357), (594, 303), (622, 378), (510, 432)], [(476, 370), (598, 319), (620, 377), (510, 430)], 6, 11.5, 3)
    slopes([(616, 313), (748, 258), (770, 325), (652, 378)], [(625, 331), (753, 275), (768, 324), (653, 376)], 6, 18)
    slopes([(774, 248), (846, 216), (852, 395), (786, 395)], [(783, 264), (836, 238), (837, 393), (787, 393)], 6, 18)
    slopes([(660, 467), (846, 464), (849, 537), (660, 539)], [(662, 469), (843, 466), (843, 519), (662, 522)], 6, 18)
    slopes([(503, 469), (637, 468), (638, 546), (503, 548)], [(505, 471), (635, 470), (635, 536), (505, 540)], 6, 11.5, 3)
    add([(594, 318), (625, 305), (652, 378), (622, 378)], 0, 7.5)
    add([(750, 262), (776, 250), (786, 335), (770, 325)], 0, 9)
    add([(637, 468), (660, 468), (660, 539), (638, 545)], 0, 8)
    # The lower rooms that ring the court, and the bridge across it on two columns.
    add([(510, 432), (622, 378), (652, 378), (770, 325), (784, 335), (744, 338), (553, 426), (550, 447), (550, 469), (505, 469)], 0, 7)
    add([(550, 447), (750, 447), (750, 468), (550, 469)], 0, 7)
    add([(744, 338), (784, 335), (787, 466), (750, 468)], 0, 7)
    add([(787, 395), (852, 395), (849, 464), (787, 466)], 0, 7.5)
    add([(794, 410), (819, 410), (819, 444), (794, 444)], 7.5, 9.5)
    add([(658, 384), (671, 377), (708, 449), (694, 453)], 8.5, 12.5)
    for x, y in ((672, 400), (687, 430)):
        add([(x - 2.5, y - 2.5), (x + 2.5, y - 2.5), (x + 2.5, y + 2.5), (x - 2.5, y + 2.5)], 0, 8.5)
    # The stores along the back, one storey under grass.
    add([(505, 548), (612, 546), (612, 645), (508, 645)], 0, 5)
    add([(612, 546), (849, 537), (858, 537), (905, 535), (905, 583), (748, 586), (748, 560), (704, 562), (704, 588), (612, 590)], 0, 5)
    add([(858, 385), (905, 385), (905, 535), (858, 537)], 0, 5)
    # The grass steps beside the road, with the steel-clad orientation theatre standing in them.
    steps([(312, 428), (362, 380), (462, 350)], [(340, 503), (418, 468), (503, 430)], 6, 1.6, 7)
    add([(382, 410), (436, 387), (452, 430), (400, 456)], 0, 9)
    # The entrance block, its deep canopy and the round light over the lobby.
    add([(118, 550), (250, 492), (318, 461), (343, 520), (328, 530), (272, 588), (244, 610), (160, 603), (150, 612)], 0, 8.5)
    add([(168, 488), (232, 458), (262, 518), (195, 547)], 6.0, 7.4)
    add([(240 + 11 * math.cos(math.pi * i / 6), 564 + 11 * math.sin(math.pi * i / 6)) for i in range(12)], 8.5, 10.2)
    # The two square halls behind the lobby.
    add([(160, 603), (238, 603), (243, 680), (163, 684)], 0, 11.5)
    add([(327, 528), (380, 578), (325, 628), (275, 585)], 0, 11.5)
    # The offices: a stone base, open columns, and the square block with its two tiers of fins.
    add([(372, 585), (508, 580), (512, 712), (376, 716)], 0, 5)
    add([(438, 612), (478, 612), (478, 656), (438, 656)], 5, 8.8)
    for x in (420, 455, 491):
        for y in (600, 668):
            add([(x - 2, y - 2), (x + 2, y - 2), (x + 2, y + 2), (x - 2, y + 2)], 5, 8.8)
    add([(412, 593), (497, 590), (499, 675), (414, 678)], 8.8, 16.2)
    add([(414, 595), (495, 592), (497, 673), (416, 676)], 16.2, 16.8)
    add([(412, 593), (497, 590), (499, 675), (414, 678)], 16.8, 24)
    add([(165, 690), (376, 682), (376, 716), (165, 735), (62, 740), (64, 712)], 0, 4.5)
    # The second grass steps, and the children's rotunda with its open court and four small wings.
    steps([(45, 598), (84, 572), (118, 550)], [(48, 655), (98, 634), (150, 612)], 4, 1.5, 6)
    ce, cn = -145.9, 62.1
    outer = s.circle(ce, cn, 16.7, 40)
    court = [(ce + 5 + 7.2 * math.cos(math.pi * i / 10), cn + 3.6 + 5.4 * math.sin(math.pi * i / 10)) for i in range(20)]
    p.append([[outer, s.ring(court)], 0, 10.5, 0, '', None, 0])
    p.append(h.part(s.box(ce + 6.5, ce + 11, cn - 1, cn + 4), 0, 12))
    for wing in ([(-171.6, 57), (-177.1, 44.4), (-157, 43.7), (-159, 53)], [(-174.8, 84.5), (-170.9, 71.1), (-161, 70), (-154, 77), (-155.7, 84)],
                 [(-147.9, 32.6), (-130.7, 24.5), (-130.5, 44), (-138, 48), (-147.5, 45.5)], [(-129.5, 49), (-115.4, 41.2), (-114.6, 56.6), (-127, 60), (-129.5, 62)]):
        p.append(h.part(s.ring(wing), 0, 5.8))
    outline = [(-177.1, 44.4), (-157, 43.7), (-147.9, 45.5), (-147.9, 32.6), (-130.7, 24.5), (-110.8, 14.5), (-96, -3.5), (-77.7, -12.2),
               (-53, -11.3), (-54.5, -20.9), (-40, -34.8), (-9.3, -41.5), (72, -73), (100.3, -82.4), (102, -33.4), (117.5, -33.4),
               (117.5, 24), (32.5, 26), (32.5, 42), (3.5, 42), (3.5, 61.5), (-36, 62.6), (-97, 68), (-127, 69.6), (-135, 75), (-146, 78.8),
               (-155.7, 84), (-174.8, 84.5), (-170.9, 71.1), (-162.5, 62), (-171.6, 57)]
    # Its mark: the office block standing on its columns behind the low front and its canopy.
    mark = ['..#####....',
            '..#.#.#....',
            '..#####....',
            '..#.#.#....',
            '..#####....',
            '...#.#.....',
            '.####.####.',
            '###########',
            '###.....###',
            '###.....###']
    # Seen from across Bailey Road, as in the photographs: the camera looks south-east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 160, 'g': mark}
