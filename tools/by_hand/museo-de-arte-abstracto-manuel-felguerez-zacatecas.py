"""Museo de Arte Abstracto Manuel Felguerez, Zacatecas: a long white seminary, later a prison, round two courts.

Mexican tourism pages date the seminary to the 19th century, the prison to 1964-1995 and the museum to 1998. The plan is
read off Esri's aerial picture (0.1 m a point, moved 1 m east towards OpenStreetMap's outline, which is a plain rectangle
about 4 m too narrow on the west), good to about 2 m. It shows the ranges round the glazed court, the small open court,
three vaulted roofs side by side over the north hall, a lower strip along the west and stone remains before the south end.
Photographs with the museum's name on the wall show the long plain front on the plaza, the tall stone portal near its
south end and the plain tower beside it; others the small court, three storeys of double-arched windows, and the two-tier
arcaded court under its glass roof. No height is published. The front (11.2 m), the portal (13 m) and the tower (13.8 m)
are scaled from people standing at the arched windows, good to about 1.5 m, and agree with the three storeys in the
court; the west strip (7.5 m) from its shadow beside that of the plaza's arcade; the vaults and the low rooms at the south
end are estimates. The ground slopes; it is drawn level.
"""


def draw(h):
    s = h.site(90, 22.78062, -102.57258)
    R = lambda pts: s.ring([((x - 500) * 0.1 + 1.0, (y - 500) * 0.1) for x, y in pts])
    p = []

    def flat(pts, top, base=0):
        p.append(h.part(R(pts), base, top))

    # The east range along the street, and the ranges across.
    flat([(738, 75), (800, 105), (548, 790), (530, 755), (468, 738), (640, 300), (662, 240), (720, 245)], 11.2)
    flat([(438, 157), (662, 240), (640, 322), (412, 238)], 11.2)
    flat([(320, 478), (556, 562), (468, 738), (440, 728), (472, 655), (300, 600), (285, 590)], 11.2)
    # The glazed court: a low glass roof on a north-south ridge.
    flat([(412, 238), (645, 320), (556, 562), (330, 478)], 10.8)
    p.append([[R([(412, 238), (527, 279), (445, 521), (330, 478)])], 10.8, 12.4, 1.6, 'skillion', 288, 0])
    p.append([[R([(527, 279), (645, 320), (556, 562), (445, 521)])], 10.8, 12.4, 1.6, 'skillion', 108, 0])
    # The north hall under three vaults.
    flat([(535, -5), (738, 75), (720, 245), (438, 157), (505, -5)], 10.6)
    for q in ([(540, -3), (612, 24), (560, 190), (482, 160)], [(614, 25), (694, 52), (645, 214), (562, 191)], [(696, 53), (740, 78), (715, 238), (647, 215)]):
        p.append([[R(q)], 10.6, 12.6, 2.0, 'round', None, 0])
    # The lower strip on the west.
    flat([(430, -45), (505, -5), (438, 157), (285, 590), (262, 672), (195, 645), (285, 405), (330, 270)], 7.5)
    # The south range with its long pitched roof; the open court stays behind it.
    flat([(192, 645), (540, 752), (510, 832), (160, 730)], 11.2)
    p.append([[R([(192, 645), (540, 752), (526, 790), (177, 686)])], 11.2, 12.4, 1.2, 'skillion', 18, 0])
    p.append([[R([(177, 686), (526, 790), (510, 832), (160, 730)])], 11.2, 12.4, 1.2, 'skillion', 198, 0])
    # On the plaza, near the south end: the stone portal, a little forward of the wall, and the tower beside it.
    flat([(525, 746), (563, 760), (535, 832), (497, 818)], 13.0)
    flat([(490, 815), (537, 833), (514, 897), (466, 880)], 13.8)
    # Before the south range: low rooms and the arched stone remains.
    flat([(160, 748), (280, 785), (270, 838), (135, 850)], 4.5)
    flat([(285, 790), (412, 822), (402, 885), (272, 868)], 7.0)
    for x in (285, 335, 385):
        flat([(x, 868), (x + 22, 874), (x + 2, 950), (x - 20, 944)], 5.0)
    o = [R([(430, -45), (535, -5), (738, 75), (800, 105), (514, 897), (387, 950), (265, 944), (135, 850), (160, 730)])]
    # Its mark: one of the double-arched windows of the court.
    mark = ['..#######..',
            '.#########.',
            '###..#..###',
            '##...#...##',
            '##.......##',
            '##.......##',
            '##.......##',
            '##.......##',
            '##.......##',
            '###########']
    # Seen from the south-east, over the plaza: portal and tower in front, the long wall behind.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
