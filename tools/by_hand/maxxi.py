"""MAXXI, Museo nazionale delle arti del XXI secolo, Via Guido Reni 4a, Flaminio, Rome (Zaha Hadid, 1998-2010), with
the old block of the Caserma Montello that it keeps on Via Guido Reni.

Sources: OpenStreetMap's outline of the museum (way 180707908, building=museum, inside the MAXXI site relation 8748353)
fixes where it stands. The plan of every part is traced from the architects' roof, ground, first and second floor plans
(published by inexhibit.com and gzt.com), laid on ten corners of that outline: they fit within about 2.5 m, at
10.5 px to the metre, which is also what the drawing's own scale bar gives. The levels are measured on the architects' two
cross-sections (same pages) at the scale of the plans; the top comes out at the published maximum, 22.90 m
(e-architect's project data). Photographs seen: aerial obliques from the north-east (e-architect) and from the east
(Arquitectura Viva), the piazza front from the east and south-east (ArchDaily, Wikipedia), the window end from the
north-east and the back from the north (Inexhibit), and the Esri World Imagery aerial.

From the sections: the long arm 5.7 to 14.7 m, over a wider ground-floor gallery 7.8 m high, its west end overhanging by
10 m; the west band 6.2 to 15.3; the band over the entrance hall 17.2; the low hall beside it 13.4; the
east band 8.6 to 18.0 at its south end; the top gallery (Gallery 5) 22.9, its window end about 18 m above the ground.
That end looks north-east and rests on the arm: it has no columns of its own. The columns stand under the piazza corner,
the arm's tip and the east band. The roof fins lie in glazed troughs level with the parapets, so they are not drawn.

Estimated from the photographs: the top of the arm's pointed end (16 m), of the bridge with the long window (11.8 m), the
slope of the east band north of its south end (14.2 to 17 m; the sloping roofs are drawn as steps), and the kept
barracks block (eaves 12.4 m, as the section gives for its twin next door; ridge 16 m; the low part to its west 6 m).
The columns are drawn upright, four to a group; there are more, and one group leans.

`along` runs east-north-east (bearing 75) with Via Guido Reni; `out` runs square to it, south-south-east, towards the
street; the pin (on the museum's east edge, over Piazza Alighiero Boetti) is the origin. Via Masaccio side is at
out = -60, the Via Guido Reni front at out = 70. The parts are given in the units of the traced roof plan (x to the
right, y down); `at` turns them into along and out.
"""


def draw(h):
    s = h.site(75)
    part = h.part
    R = s.ring
    p = []

    def at(x, y):
        return (0.0949675 * x + 0.0035283 * y - 142.064, -0.0035283 * x + 0.0949675 * y - 65.961)

    def add(pts, base, top, roof=0, shape=''):
        p.append(part(R([at(x, y) for x, y in pts]), base, top, roof, shape))

    # The ground floor: the gallery under the long arm, the glazed lobby, and the auditorium under the west band.
    add([(165, 88), (740, 88), (820, 113), (880, 165), (960, 262), (1150, 512), (1150, 780), (935, 505), (925, 400),
         (880, 310), (800, 264), (750, 258), (165, 258)], 0, 7.8)
    add([(1150, 283), (1297, 468), (1297, 950), (1370, 1145), (1370, 1222), (1250, 1222), (1250, 900), (1150, 775)], 0, 5.9)
    add([(935, 505), (1148, 780), (1148, 1040), (1105, 1085), (1105, 1222), (970, 1222), (970, 800), (930, 745)], 0, 6.2)
    # The long arm (Gallery 2) along Via Masaccio, bending under the top gallery to its pointed end on the piazza.
    add([(58, 128), (940, 128), (989, 129), (1060, 152), (1134, 207), (1240, 338), (1060, 317), (1041, 295), (1000, 266),
         (948, 256), (58, 258)], 5.7, 14.7)
    add([(1240, 338), (1347, 471), (1310, 625), (1060, 317)], 5.7, 15.2)
    add([(1347, 471), (1383, 554), (1445, 735), (1336, 657), (1310, 625)], 5.9, 16.0)
    # The terrace and stairs hung on the arm's south side.
    add([(220, 260), (650, 260), (560, 298), (480, 313), (220, 313)], 5.5, 9.0)
    # The east band (Gallery 3): it leaves the arm at the bend, passes under the top gallery and climbs to the south.
    add([(780, 258), (953, 258), (1181, 554), (1056, 652), (922, 481), (905, 370), (850, 285)], 5.9, 14.2)
    add([(1181, 554), (1320, 772), (1185, 805), (1056, 652)], 5.9, 15.0)
    add([(1320, 772), (1430, 910), (1284, 942), (1185, 805)], 5.9, 16.0)
    add([(1430, 910), (1500, 1005), (1530, 1040), (1400, 1090), (1284, 942)], 7.0, 17.0)
    # Its south end, whose walls lean out towards the foot.
    add([(1530, 1040), (1550, 1075), (1552, 1350), (1412, 1350), (1412, 1125), (1400, 1090)], 8.6, 18.0)
    add([(1530, 1040), (1560, 1085), (1573, 1180), (1573, 1390), (1480, 1390), (1480, 1350), (1412, 1350), (1412, 1125)], 8.6, 12.0)
    add([(1530, 1040), (1555, 1080), (1563, 1180), (1563, 1370), (1412, 1370), (1412, 1125)], 12.0, 15.0)
    # The bridge with the long window, over the piazza between the arm's end and the east band.
    add([(1260, 598), (1310, 632), (1385, 680), (1445, 735), (1550, 870), (1535, 925), (1530, 1040), (1500, 995),
         (1505, 905), (1400, 770), (1330, 710), (1230, 650)], 5.9, 11.8)
    # The west band (Gallery 4), running out to Via Guido Reni over a low block.
    add([(918, 645), (1102, 885), (1102, 1222), (1026, 1222), (1026, 1452), (912, 1452), (915, 1100), (972, 1050),
         (970, 830), (918, 740)], 6.2, 15.3)
    add([(862, 1222), (1045, 1222), (1045, 1450), (862, 1450)], 0, 6.0)
    # The low hall between the middle and east bands.
    add([(1262, 1030), (1340, 1130), (1372, 1180), (1372, 1222), (1262, 1222)], 0, 13.4)
    # The middle band over the entrance hall, stepping up north to the top gallery.
    add([(1102, 1100), (1262, 1100), (1262, 1222), (1102, 1222)], 0, 17.2)
    add([(1102, 1222), (1262, 1222), (1262, 1292), (1102, 1292)], 12.4, 17.2)
    add([(1102, 990), (1262, 990), (1262, 1100), (1102, 1100)], 0, 18.2)
    add([(1102, 885), (1240, 885), (1262, 930), (1262, 990), (1102, 990)], 0, 19.4)
    add([(1016, 773), (1170, 805), (1240, 885), (1102, 885)], 6.2, 20.7)
    # Gallery 5, the top: its body lying across the arm and the east band, and the window end over the piazza.
    add([(935, 555), (1230, 330), (1365, 503), (1130, 665), (1100, 690), (1097, 725), (1115, 757), (1170, 805), (1016, 773),
         (925, 655), (913, 615), (917, 580)], 14.2, 22.9)
    add([(1230, 330), (1276, 294), (1383, 490), (1365, 503)], 16.8, 22.9)
    add([(1276, 294), (1323, 258), (1401, 478), (1383, 490)], 17.8, 22.9)
    # The columns: under the arm's end, the bridge's corner, the east band's side and its south end.
    for (x0, y0), (x1, y1), top in [((1338, 545), (1360, 605), 5.9), ((1483, 850), (1515, 885), 5.9),
                                    ((1442, 948), (1475, 988), 7.0), ((1545, 1125), (1548, 1195), 8.6),
                                    ((1480, 1342), (1520, 1342), 8.6)]:
        for i in range(4):
            a, o = at(x0 + (x1 - x0) * i / 3, y0 + (y1 - y0) * i / 3)
            p.append(part(s.circle(a, o, 0.25, 6), 0, top))
    # The barracks block kept from the Caserma Montello, on Via Guido Reni, under a hipped tile roof.
    add([(1045, 1222), (1478, 1222), (1478, 1450), (1045, 1450)], 0, 16.0, 3.6, 'hipped')
    # The ground the building covers, as OpenStreetMap outlines it (way 180707908), in along/out.
    outline = [(-125.5, -58.1), (-72.6, -60.0), (-68.6, -59.4), (-66.0, -58.5), (-63.8, -57.1), (-50.0, -58.6),
               (-44.9, -57.8), (-39.7, -55.6), (-35.6, -52.2), (-31.9, -48.6), (-25.0, -40.2), (-14.9, -48.1),
               (-6.6, -26.4), (-12.1, -22.0), (-8.8, -17.3), (-0.3, -0.3), (8.5, 12.5), (7.6, 16.1), (7.0, 20.1),
               (7.2, 24.3), (7.2, 28.4), (8.9, 32.1), (10.0, 36.3), (10.8, 57.8), (2.8, 57.9), (3.7, 68.3), (-56.0, 70.0),
               (-56.3, 54.4), (-56.4, 48.7), (-51.3, 48.5), (-53.2, -28.3), (-53.7, -31.9), (-55.1, -35.5),
               (-57.1, -38.5), (-59.8, -41.0), (-63.0, -43.1), (-66.0, -44.2), (-70.2, -44.4), (-135.1, -41.0),
               (-135.6, -53.8), (-125.5, -54.1)]
    # Its mark: the top gallery with its big window, resting on the curved bands, the piazza side raised on columns.
    mark = ['.....######',
            '.....#...##',
            '.....#...##',
            '....#######',
            '########...',
            '##########.',
            '##########.',
            '.#.#.####..',
            '.#.#.####..']
    # Seen from the piazza, the camera looking west: the bridge's long window, the pointed end and the top gallery's window.
    return {'o': [R(outline)], 'p': p, 'v': 262, 'g': mark}
