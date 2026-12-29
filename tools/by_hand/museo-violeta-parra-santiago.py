"""Museo Violeta Parra, Santiago (Undurraga Deves, Cristian Undurraga; built 2012 to 2014, opened 2015; restored 2026).

A long concrete building that winds like the side of a guitar: a square auditorium at the west end, then a band that
bends in over the entrance court, swells out, and narrows to a point on Avenida Vicuna Mackenna. The band hangs over the
court on the west and lifts off the ground again toward the avenue, while its roof climbs. Behind it a round garden.

Measured: the plan, digitised from the architects' level 2 plan and laid on OpenStreetMap's outline (way 578687360) by
its straight north wall, 91.5 m long; the two agree within about 1 m. Heights are read off the architects' south
elevation and sections at the same scale: auditorium and west part 8.1 m, rising to 9.3 m at the avenue; the soffit over
the entrance 3.7 m, at the avenue end 3.4 m; the garden wall 6.7 m (drawings on ArchDaily and Arquitectura Viva).
Estimated: the low roofs on the garden side (3.9 m) and the lift drum (5 m).
Seen: the court side from two places, a view from a tower to the west, inside, Esri's aerial view.

`along` runs east-north-east up the north wall from its west end, `out` runs away from it toward the court.
"""


def draw(h):
    s = h.site(67.3, -33.4389826 + 4.7 / 111320, -70.6354689 - 45.3 / 92893)
    part = h.part

    def m(pts):          # from the plan's own grid (18 to the metre) to metres
        return [((x - 183) / 18, (y - 725) / 18) for x, y in pts]

    def height(a):       # the roof's climb
        x = a * 18 + 183
        return 8.1 + max(0, min(1, (x - 930) / 700)) * 1.2

    def climb(pts, base):
        """A piece whose flat roof climbs eastward."""
        q = m(pts)
        lo, hi = height(min(a for a, _ in q)), height(max(a for a, _ in q))
        if hi - lo < .05:
            return [[s.ring(q)], base, round(hi, 2), 0, '', None, 0]
        return [[s.ring(q)], base, round(hi, 2), round(hi - lo, 2), 'skillion', 247.3, 0]
    p = []
    # The auditorium, and the lower rooms behind it.
    p.append(part(s.ring(m([(214, 830), (270, 800), (330, 788), (385, 788), (425, 950), (440, 1053), (290, 1097), (240, 1028), (262, 1012)])), 0, 8.1))
    p.append(part(s.ring(m([(183, 725), (363, 725), (385, 788), (330, 788), (270, 800), (214, 830)])), 0, 3.9))
    # Over the entrance court the band stands clear of the ground.
    p.append(part(s.ring(m([(425, 950), (415, 885), (445, 870), (520, 850), (600, 835), (680, 838), (760, 862), (830, 890), (800, 952), (770, 937), (710, 912),
                            (660, 905), (610, 912), (570, 928), (535, 955), (510, 990), (497, 1037), (440, 1053)])), 3.7, 8.1))
    # Under it, the glazed hall and the low roofs beside the round garden.
    p.append(part(s.ring(m([(363, 725), (722, 725), (745, 790), (790, 855), (830, 890), (815, 922), (740, 872), (660, 850), (580, 852), (515, 880),
                            (480, 930), (470, 985), (435, 985), (415, 885)])), 0, 3.7))
    p.append(part(s.ring(m([(1195, 725), (1355, 725), (1370, 755), (1330, 795), (1260, 855), (1180, 905), (1090, 932), (1020, 940), (1110, 900), (1165, 840), (1190, 780)])), 0, 3.9))
    p.append(part(s.circle((917 - 183) / 18, (882 - 725) / 18, 1.7, 20), 0, 5))
    # The band itself, down to the ground, with its level part first.
    p.append(part(s.ring(m([(830, 890), (880, 905), (930, 926), (930, 975), (880, 952), (815, 922)])), 0, 8.1))
    p.append(climb([(930, 926), (950, 935), (1010, 940), (1090, 932), (1180, 905), (1260, 855), (1330, 795), (1370, 755), (1355, 725), (1580, 725), (1605, 806),
                    (1500, 875), (1400, 915), (1310, 953), (1225, 983), (1165, 1002), (1100, 1009), (1040, 1004), (980, 991), (930, 975)], 0))
    # Its glazed front, hung out over the court; the lower edge lifts toward the avenue.
    front = [(815, 922), (880, 952), (930, 975), (980, 991), (1040, 1004), (1100, 1009), (1165, 1002), (1225, 983), (1310, 953), (1400, 915), (1500, 875), (1605, 833)]
    edge = [(800, 952), (860, 982), (915, 1008), (970, 1027), (1035, 1042), (1100, 1047), (1170, 1040), (1240, 1020), (1325, 984), (1415, 946), (1515, 906), (1625, 862)]
    lift = [2.4, 1.2, .3, .4, .7, 1.1, 1.5, 1.9, 2.3, 2.7, 3.2]
    for i, z in enumerate(lift):
        p.append(climb([front[i], front[i + 1], edge[i + 1], edge[i]], z))
    # The point on the avenue.
    p.append(part(s.ring(m([(1580, 725), (1828, 725), (1815, 780), (1605, 806)])), 0, 9.3))
    # The wall that closes the garden to the north.
    p.append(part(s.box(-4.9, 65, -.4, 0), 0, 6.7))

    outline = s.ring(m([(183, 725), (1828, 725), (1815, 780), (1605, 806), (1625, 862), (1515, 906), (1415, 946), (1325, 984), (1240, 1020), (1170, 1040),
                        (1100, 1047), (1035, 1042), (970, 1027), (915, 1008), (860, 982), (770, 937), (710, 912), (660, 905), (610, 912), (570, 928), (535, 955),
                        (510, 990), (497, 1037), (290, 1097), (240, 1028), (262, 1012)]))
    # The winding band seen from above, as from the tower: the hall, the waist, the swell, the point.
    mark = ['.........##',
            '........##.',
            '.......###.',
            '......###..',
            '..#######..',
            '.######....',
            '###........',
            '####.......',
            '.###.......']
    return {'o': [outline], 'p': p, 'v': 345, 'g': mark}
