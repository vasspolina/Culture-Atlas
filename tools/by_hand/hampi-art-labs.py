"""Hampi Art Labs, Toranagallu (Sameep Padora and Associates; ArchDaily dates it 2023, open since February 2024).

From the architects' floor plan and four sections on ArchDaily, its photographs there (the long red wall that lifts into
arches, the canopy on one pier, the planted terraces, the five artists' houses) and Esri's aerial picture. Nothing is
mapped in OpenStreetMap. The plan was laid on the aerial by five corners of the building and the houses: they agree to about 1 m
and give the plan's scale. Heights are measured off the sections with that scale (gallery roof 6 m falling to 4.8 m,
houses 4.3 m), so they are read from drawings, not published figures. The points below are the plan's own picture
points, turned into metres by `P`: `along` runs east with the road front (bearing 102), `out` runs south from the
building's south wall. The lawns' mounds and the road wall are left out.
"""
import math

M = 0.19157


def draw(h):
    s = h.site(102.1, 15.17632 - 51.1 / 111320, 76.62035 - 35.3 / 107440)
    part = h.part

    def P(pts):
        return s.ring([((x - 267) * M, (y - 866) * M) for x, y in pts])

    def bean(line, w, n=8):
        """A band of half-width w along a bent line, with round ends: a house's plan."""
        left, right = [], []
        for i, (x, y) in enumerate(line):
            a, b = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
            if i in (0, len(line) - 1):
                k = -1 if i == 0 else 1
                for j in range(n + 1):
                    t = math.pi * j / n
                    c, q = math.cos(t) * w, math.sin(t) * w * 0.8
                    pt = (x - u[1] * c * -k + u[0] * q * k, y + u[0] * c * -k + u[1] * q * k)
                    (left if i == 0 else right).append(pt)
            else:
                left.append((x + u[1] * w, y - u[0] * w))
                right.append((x - u[1] * w, y + u[0] * w))
        return left + right[-(n + 1):] + right[:-(n + 1)][::-1]

    p = []
    # The west wing: studios, with the wall that swells out over an arcade towards the garden.
    west = [(267, 866), (267, 546), (312, 546), (322, 575), (345, 603), (365, 625), (385, 640), (402, 665), (408, 690),
            (404, 712), (390, 728), (377, 745), (372, 765), (380, 785), (395, 800), (410, 806), (420, 804), (420, 866)]
    p.append(part(P(west), 3.0, 6.1))
    p.append(part(P([(267, 822), (267, 546), (312, 546), (322, 575), (345, 603), (360, 625), (360, 740), (366, 765),
                     (374, 787), (390, 800), (375, 822)]), 0, 3.0))
    p.append(part(P([(312, 560), (322, 575), (345, 603), (385, 640), (384, 646), (362, 660), (350, 630)]), 0, 3.0))
    p.append(part(P([(372, 724), (388, 740), (377, 750), (374, 780), (366, 765)]), 0, 3.0))
    # The arched passage at the south-west corner: its two feet.
    p.append(part(P([(267, 866), (267, 822), (325, 814), (337, 814), (337, 832), (320, 838), (306, 862), (296, 866)]), 0, 3.0))
    p.append(part(P([(368, 812), (386, 814), (420, 806), (420, 866), (410, 866), (398, 856), (388, 838), (368, 834)]), 0, 3.0))
    # The north end: a round room behind planted terraces that step down to the path, and the bridge to the studios.
    p.append(part(P([(267, 532), (267, 420), (287, 420), (292, 434), (308, 447), (322, 462), (327, 477), (322, 494), (308, 530)]), 0, 5.4))
    for k in range(4):
        w = 3.5 * (k + 1)
        p.append(part(P([(287, 420 - w), (296 + w, 432 - w), (312 + w, 446 - w * 0.6), (326 + w, 462), (329 + w, 478),
                         (324 + w, 496), (309 + w, 529), (300, 529), (300, 440)]), 0, 4.6 - 1.1 * k))
    p.append(part(P([(267, 546), (267, 532), (304, 532), (312, 546)]), 2.8, 5.4))
    # The south wing: galleries along the road, the wall lifting over a second arcade; the roof falls to the court.
    p.append(part(P([(420, 866), (420, 804), (430, 797), (460, 780), (490, 773), (515, 777), (515, 866)]), 3.0, 6.0))
    p.append(part(P([(420, 866), (420, 804), (452, 789), (470, 802), (510, 802), (515, 795), (515, 866)]), 0, 3.0))
    p.append(part(P([(515, 866), (515, 777), (542, 783), (542, 866)]), 0, 5.6))
    p.append(part(P([(542, 866), (542, 783), (560, 786), (615, 789), (615, 822), (600, 815), (585, 813), (570, 815), (561, 824),
                     (558, 845), (550, 866)]), 0, 5.1))
    p.append(part(P([(615, 789), (650, 788), (690, 786), (690, 822), (684, 836), (688, 850), (700, 859), (700, 866), (620, 866),
                     (611, 845), (609, 828), (615, 822)]), 0, 4.9))
    # The curled end round its small court, and the canopy that reaches over the drive to one pier.
    p.append(part(P([(700, 866), (700, 859), (715, 862), (730, 856), (738, 842), (737, 828), (728, 815), (714, 810), (700, 810),
                     (690, 818), (690, 786), (735, 781), (775, 785), (812, 796), (838, 815), (846, 833), (834, 852), (805, 864), (780, 868)]),
                  3.0, 4.9))
    p.append(part(P([(700, 866), (700, 859), (715, 862), (730, 856), (738, 842), (788, 845), (780, 858), (755, 866)]), 0, 3.0))
    p.append(part(P([(700, 810), (700, 800), (715, 794), (740, 793), (765, 799), (782, 812), (791, 832), (782, 834), (768, 818),
                     (745, 806), (725, 808), (736, 822), (730, 826), (716, 811)]), 0, 3.0))
    p.append(part(P([(833, 821), (840, 821), (841, 840), (833, 841)]), 0, 3.0))
    # The five artists' houses: leaning walls under a wider roof.
    houses = [([(357, 146), (388, 174), (388, 214), (354, 268)], 17), ([(490, 72), (460, 108), (460, 152), (492, 192)], 17),
              ([(570, 155), (581, 195), (565, 236)], 17), ([(432, 268), (482, 254), (524, 266)], 17), ([(401, 82), (391, 104)], 17)]
    for line, w in houses:
        p.append(part(P(bean(line, w)), 0, 3.0))
        p.append(part(P(bean(line, w + 4)), 3.0, 4.3))
    # The planted ramp that climbs from the garden to the southern house's roof.
    left = [(375, 434), (374, 402), (373, 370), (373, 340), (384, 304), (408, 272)]
    right = [(396, 434), (399, 402), (401, 370), (404, 336), (418, 312), (441, 290)]
    for k in range(5):
        p.append(part(P([left[k], left[k + 1], right[k + 1], right[k]]), 0, 0.7 + 0.8 * k))
    o = [P([(267, 866), (267, 420), (287, 420), (322, 462), (327, 477), (308, 530), (322, 575), (365, 625), (402, 665), (408, 690),
            (377, 745), (380, 785), (410, 806), (460, 780), (490, 773), (560, 786), (690, 786), (775, 785), (838, 815), (846, 833),
            (834, 852), (780, 868)])] + [P(bean(line, w + 4)) for line, w in houses]
    # Its mark: the long wall lifting over its ribbed arch.
    mark = ['...####....',
            '.########..',
            '###########',
            '###########',
            '####...####',
            '###.#.#.###',
            '##.#.#.#.##']
    # Seen from the garden, as in the photographs: the camera looks south-west into the bend of the two wings.
    return {'o': o, 'p': p, 'v': 215, 'g': mark}
