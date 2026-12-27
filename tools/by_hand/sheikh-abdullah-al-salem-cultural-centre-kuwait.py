"""Sheikh Abdullah Al-Salem Cultural Centre, Kuwait City (SSH, named as lead designer).

OpenStreetMap maps only the site, as one block. The plan here is traced from Esri's aerial picture at 0.25 m a cell:
six long slabs on legs in three rows of two, the lower halls that lean on both sides of each, the hall beside the
south-east pair, and the two-lobed canopy of white lattice that runs over the street between them. The heights are
estimates from two oblique photographs by SSH (e-architect.com, 30 Nov 2017), measured against the traced lengths:
slabs about 19 m with their lower 3 m open, the halls north of them about 15.5 m, those south of them 10 to 14 m, the
canopy just above the slabs. The aerial picture leans, so every roof is moved 6 m back north; that shift is a guess too.
The canopy's rise and fall is simplified. `along` runs east and `out` south from the middle of the complex.
"""
C = (29.34375, 48.04117)
LEAN = 6.0


def draw(h):
    s = h.site(90, *C)
    part = h.part

    def xy(q):
        return ((q[0] - 700) / 4, (q[1] - 700) / 4 - LEAN)

    def ring(*pts):
        return s.ring([xy(q) for q in pts])
    p = []
    slabs = [((340, 88), (790, 292), (772, 326), (322, 120)), ((848, 328), (1385, 568), (1365, 602), (838, 362)),
             ((212, 440), (650, 658), (632, 694), (194, 470)), ((722, 690), (1155, 888), (1138, 924), (715, 728)),
             ((50, 648), (478, 976), (456, 1010), (28, 680)), ((530, 1032), (932, 1318), (910, 1352), (508, 1058))]
    for a, b, c, d in slabs:
        p.append(part(ring(a, b, c, d), 3.0, 19.0))
        # the legs under it, as a core set back from both ends
        def mix(q, r, t):
            return (q[0] + (r[0] - q[0]) * t, q[1] + (r[1] - q[1]) * t)
        p.append(part(ring(mix(a, b, .28), mix(a, b, .98), mix(d, c, .98), mix(d, c, .28)) if a[0] < 520 else
                      ring(mix(a, b, .02), mix(a, b, .72), mix(d, c, .72), mix(d, c, .02)), 0, 3.0))
    halls = [(15.5, (570, 48), (850, 215), (790, 275), (505, 148)), (10, (512, 210), (700, 285), (770, 325), (690, 345), (640, 335), (492, 238)),
             (15.5, (945, 235), (1170, 378), (1132, 438), (886, 318)), (10.5, (845, 365), (1122, 492), (1062, 588), (832, 440)),
             (9, (515, 328), (660, 380), (640, 430), (478, 402)), (14, (435, 445), (640, 510), (625, 600), (404, 510)),
             (10.5, (330, 542), (628, 680), (580, 722), (296, 624)),
             (14.5, (770, 622), (1056, 715), (1016, 806), (745, 678)), (10, (738, 738), (972, 848), (952, 884), (745, 812)),
             (15, (240, 692), (518, 852), (470, 958), (196, 746)), (12, (220, 836), (430, 988), (404, 1034), (172, 908)),
             (15, (640, 988), (850, 1106), (794, 1196), (560, 1026)), (14, (520, 1062), (780, 1258), (738, 1314), (456, 1150)),
             (7, (832, 905), (982, 962), (940, 1072), (784, 984))]
    for q in halls:
        p.append(part(ring(*q[1:]), 0, q[0]))
    # The canopy: its two edges, from the sea end to the south end; each side is a band, open lattice between them.
    left = [(850, 245), (790, 318), (690, 385), (620, 450), (588, 540), (610, 620), (660, 690),
            (590, 745), (530, 830), (492, 930), (468, 1020), (415, 1095)]
    right = [(886, 245), (858, 318), (836, 385), (826, 450), (790, 540), (745, 620), (715, 690),
             (742, 745), (758, 830), (730, 930), (590, 1015), (450, 1108)]
    rise = [21.5, 21.5, 22, 23, 24, 23.5, 22.5, 23, 24, 23.5, 22, 21.5]

    def at(i, t):
        a, b = left[i], right[i]
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for i in range(11):
        z = (rise[i] + rise[i + 1]) / 2
        if i in (0, 5, 6, 10):
            p.append(part(ring(at(i, 0), at(i, 1), at(i + 1, 1), at(i + 1, 0)), z - 1.2, z))
        else:
            p.append(part(ring(at(i, 0), at(i, .36), at(i + 1, .36), at(i + 1, 0)), z - 1.2, z))
            p.append(part(ring(at(i, .68), at(i, 1), at(i + 1, 1), at(i + 1, .68)), z - 1.2, z))
    for i, t in ((3, .2), (4, .85), (5, .2), (7, .8), (8, .2), (9, .5)):
        a, o = xy(at(i, t))
        p.append(part(s.circle(a, o, 0.7, 8), 0, rise[i] - 1.2))
    o = ring((320, 85), (570, 48), (850, 215), (945, 235), (1170, 378), (1385, 568), (1365, 602), (1062, 588), (1056, 715), (1155, 888),
             (1138, 924), (982, 962), (940, 1072), (850, 1106), (932, 1318), (910, 1352), (738, 1314), (456, 1150), (415, 1095), (172, 908),
             (28, 680), (50, 648), (240, 692), (296, 624), (194, 470), (212, 440), (404, 510), (478, 402), (515, 328), (492, 238), (322, 120))
    # From above, as it is best known: the canopy's two lobes winding between the rows of slabs.
    mark = ['....#......',
            '###.##.####',
            '...#.#.....',
            '...#..#....',
            '###.##.####',
            '....##.....',
            '...#..#....',
            '...#.#.....',
            '###.#..####',
            '....#......']
    return {'o': [o], 'p': p, 'v': 30, 'g': mark}
