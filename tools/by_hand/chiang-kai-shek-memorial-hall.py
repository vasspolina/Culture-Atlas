"""National Chiang Kai-shek Memorial Hall, Zhongzheng District, Taipei (Yang Cho-cheng; begun 31 October 1976, opened 5 April 1980).

From the frontal view across Liberty Square (Wikimedia Commons, "Chiang Kai-shek memorial amk.jpg"), Esri World Imagery
of the terrace from above, OpenStreetMap's outline and parts, and the published figures: the hall faces west toward the
square's gate; it stands 70 m high (zh.wikipedia; the hall's own English page gives 76 m); a square white hall under a
two-eaved octagonal roof of blue glazed tile; 84 granite steps up the front (89 with the five inside). Published: the
70 m and the steps. From OpenStreetMap, checked against the imagery: the three-tiered terrace's outer square (124 m),
its second tier (100 m), the hall's square (49 m) and its central bays (22 m wide, 2.6 m proud), the stair's 40 m
front. Estimated: the top tier (76 m), the tier heights (5, 10 and 14.5 m, the stair's rise at about 17 cm a step), the
hall's batter (49 m at the terrace to 44 m at the cornice), and the roof's bands, eaves and finial, scaled from the
photograph to the 70 m top. `along` runs north-northeast along the west front (bearing 28.3); `out` runs
east-southeast into the hall, so the stair lies at negative out.
"""
import math


def draw(h):
    s = h.site(28.3)
    part = h.part
    ca, co = 7.95, 0.3            # the hall's middle

    def sq(hw, a=ca, o=co, ho=None):
        ho = hw if ho is None else ho
        return s.box(a - hw, a + hw, o - ho, o + ho)

    def octagon(apothem):
        r = apothem / math.cos(math.pi / 8)
        return s.ring([(ca + r * math.cos(math.pi / 8 + i * math.pi / 4), co + r * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)])

    p = []
    # The terrace: three tiers, each square, stepping in toward the hall.
    p.append(part(s.box(-54.6, 69.9, -61.7, 61.8), 0, 5.0))
    p.append(part(s.box(-42.1, 58.0, -49.7, 49.8), 5.0, 10.0))
    p.append(part(s.box(-30.1, 46.0, -37.7, 37.8), 10.0, 14.5))
    # The great stair on the west front, rising from the square to the door, in eight flights' worth of blocks.
    o0, o1, n = -85.1, -26.8, 8
    for i in range(n):
        lo = o0 + (o1 - o0) * i / n
        wide = 20.0 if lo < -61.7 else 16.0
        p.append(part(s.box(ca - wide, ca + wide, lo, o1), 0, round(14.5 * (i + 1) / n, 2)))
    # The hall: a white square with battered walls, a central bay proud on each side, and an attic band.
    z = 14.5
    for top, hw in ((22.0, 24.5), (29.0, 23.6), (35.5, 22.7)):
        p.append(part(sq(hw), z, top))
        bay = hw + 2.6
        p.append(part(sq(11.0, ho=bay), z, top))
        p.append(part(sq(bay, ho=11.0), z, top))
        z = top
    p.append(part(sq(22.2), 35.5, 38.5))
    # The roof: two octagonal eaves of blue tile over bracket bands, the upper rising to the finial.
    p.append(part(octagon(20.5), 38.5, 42.0))
    p.append(part(octagon(22.5), 42.0, 43.0))
    p.append(part(octagon(20.5), 43.0, 44.6))
    p.append(part(octagon(18.5), 44.6, 46.5))
    p.append(part(octagon(17.3), 46.5, 50.8))
    p.append(part(octagon(19.5), 50.8, 51.6))
    p.append(part(octagon(17.5), 51.6, 63.0, 11.4, 'pyramidal'))
    p.append(part(s.circle(ca, co, 1.2, 12), 63.0, 65.0))
    p.append(part(s.circle(ca, co, 1.8, 16), 65.0, 70.0, 5.0, 'onion'))
    # The ground it covers: the outer tier and the stair, as OpenStreetMap outlines them.
    outline = h_outline(s)
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '...#####...',
            '###########',
            '..#######..',
            '..##...##..',
            '..##...##..',
            '####...####',
            '###########']
    # Seen from Liberty Square, as in the photographs: the camera looks east-southeast at the west front.
    return {'o': [outline], 'p': p, 'v': 118, 'g': mark}


def h_outline(s):
    pts = [(69.9, -61.7), (28.0, -61.7), (28.0, -85.1), (-12.0, -85.1), (-12.0, -61.7), (-54.6, -61.7), (-54.6, 61.8),
           (69.9, 61.8)]
    return s.ring(pts)
