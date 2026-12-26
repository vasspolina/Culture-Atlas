"""Instituto Ricardo Brennand, Várzea, Recife: a brick castle in a moat and two crenellated galleries round a lawn.

Three buildings of the museum are drawn: the Castelo São João (the arms museum), the long picture gallery with the round
tower at its door and an octagon at its far end, and the gallery with the pointed arcade and a second round tower. Drawn
from a satellite view (Esri World Imagery, about 0.2 m a cell), on which every turret can be placed; two drone views and
ground photographs (the institute's own site, meer.com, Flickr). OpenStreetMap's outlines of the galleries agree with it to a few
metres; it has the castle some 12 m further west, and the satellite's place is used. No height is published: they are
estimated from the people at the doors and from the known plan widths, 14.5 m for the castle's gate towers, 13.5 and 12.5 m
for the round towers, 7 to 11 m for the walls. The ground slopes; it is drawn level. The Gothic chapel, which stands
apart in the park, is not drawn. `along` runs east and `out` south from the pin.
"""
import math


def draw(h):
    s = h.site(90)
    p = []

    def m(x, y):        # a cell of the satellite crop, to metres
        return (0.2 * x - 30, 0.2 * y - 100)

    def ring(*c):
        return s.ring([m(*q) for q in c])

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    def tower(x, y, r, top, head=1.6, flare=0.4, n=8, base=0):
        a, o = m(x, y)
        t = math.pi / n if n == 8 else 0
        def c(rad):
            return s.ring([(a + rad * math.cos(t + 2 * math.pi * i / n), o + rad * math.sin(t + 2 * math.pi * i / n)) for i in range(n)])
        add(c(r), base, top - head)
        add(c(r + flare), top - head, top)

    # THE CASTLE. The hall on its battered base, turrets at its corners.
    hall = [(252, 162), (318, 160), (347, 224), (302, 252), (268, 190)]
    add(ring((250, 160), (322, 158), (366, 236), (304, 268), (262, 192)), 0, 3.6)
    add(ring(*hall), 3.6, 10.0)
    add(ring((250, 160), (319, 158), (349, 225), (302, 254), (266, 190)), 10.0, 11.0)
    add(ring((287, 203), (309, 190), (320, 211), (298, 224)), 11.0, 11.7)            # its skylight
    for x, y in ((347, 226), (302, 253), (262, 181), (248, 159)):
        tower(x, y, 1.7, 12.0)
    # The gatehouse: four octagonal turrets clustered over the door, on one battered foot.
    add(ring((292, 116), (316, 98), (348, 144), (340, 158), (306, 170), (284, 142)), 0, 6.0)
    add(ring((302, 122), (318, 122), (324, 142), (308, 148)), 6.0, 13.0)
    for x, y in ((293, 130), (316, 113), (331, 141), (308, 155)):
        tower(x, y, 2.0, 14.5, 2.0, 0.45, base=6.0)
    add(ring((338, 124), (384, 100), (389, 109), (345, 135)), 0, 1.6)                # the steps to it
    # The lower wing on the moat behind.
    add(ring((192, 134), (240, 108), (252, 112), (268, 142), (254, 162), (216, 164), (208, 156)), 0, 7.4)
    add(ring((208, 156), (219, 164), (240, 208), (230, 212)), 0, 4.0)
    for x, y, r in ((188, 139, 1.8), (244, 104, 2.1), (242, 228, 2.0)):
        tower(x, y, r, 8.8)

    # THE LONG GALLERY, one storey of brick, and its glazed skylights.
    body = [(45, 432), (150, 430), (276, 425), (310, 475), (360, 520), (425, 536), (460, 614), (300, 602), (240, 586), (195, 606), (75, 575),
            (20, 537), (6, 510), (8, 472), (44, 480)]
    add(ring(*body), 0, 6.6)
    add(ring((402, 534), (425, 540), (460, 614), (436, 611)), 6.6, 7.6)              # the raised front over the door
    tower(470, 615, 3.1, 13.5, 3.0, 0.5, 24)
    a, o = m(470, 615)
    add(s.circle(a, o, 3.8, 24), 0, 3.6)
    tower(425, 541, 2.7, 8.8)
    for i in range(7):
        x, y = 80 + 17 * i, 554 + 4 * i
        add(ring((x - 7, y - 8), (x + 7, y - 5), (x + 5, y + 8), (x - 8, y + 5)), 6.6, 7.9, 1.0, 'pyramidal')
    for x, y in ((93, 487), (152, 499), (245, 519), (304, 532), (390, 535)):
        add(ring((x - 9, y - 9), (x + 9, y - 9), (x + 9, y + 9), (x - 9, y + 9)), 6.6, 7.8, 0.9, 'pyramidal')
    # The octagon at its far end, with the two lower rounds beside it.
    a, o = -38.8, -11.9
    def octagon(a, o, r):
        return s.ring([(a + r * math.cos(math.pi / 8 + math.pi / 4 * i), o + r * math.sin(math.pi / 8 + math.pi / 4 * i)) for i in range(8)])
    add(octagon(a, o, 10.2), 0, 10.0)
    add(octagon(a, o, 10.5), 10.0, 11.2)
    add(octagon(a, o, 3.4), 11.2, 12.6, 1.0, 'pyramidal')
    add(octagon(-48.4, 1.4, 6.8), 0, 9.6)
    add(s.circle(-38.8, 3.0, 3.8, 16), 0, 9.6)

    # THE GALLERY WITH THE ARCADE: the tall block, the low arcade along two sides, the entrance arm and its round tower.
    add(ring((572, 725), (722, 752), (702, 894), (545, 862)), 0, 9.4)
    add(ring((556, 690), (648, 709), (646, 740), (574, 726), (547, 862), (522, 856)), 0, 6.4)
    add(ring((660, 665), (715, 673), (705, 752), (646, 740)), 0, 9.0)
    add(ring((722, 768), (757, 774), (740, 894), (702, 894)), 0, 6.0)
    tower(721, 678, 3.6, 12.5, 2.6, 0.5, 24)

    outline = [ring((186, 132), (244, 97), (270, 122), (292, 116), (316, 98), (348, 144), (366, 236), (304, 268), (242, 238), (232, 226)),
               ring((45, 432), (276, 425), (310, 475), (360, 520), (425, 530), (486, 615), (470, 632), (240, 590), (195, 606), (75, 575), (20, 537),
                    (-45, 515), (-100, 475), (-98, 430), (-65, 340), (-20, 338), (8, 380), (8, 430)),
               ring((556, 690), (648, 709), (660, 665), (721, 658), (742, 678), (722, 752), (757, 774), (740, 894), (702, 894), (522, 856))]
    # Its mark: the twin turrets of the castle's gate and the door between them.
    mark = ['#.#.....#.#',
            '###.....###',
            '###.#.#.###',
            '.#########.',
            '.#########.',
            '.####.####.',
            '.#########.',
            '.###...###.',
            '####...####',
            '####...####',
            '####...####']
    # Opens from the east-northeast, over the lake, as in the drone view: the castle's gate in front.
    return {'o': outline, 'p': p, 'v': 250, 'g': mark}
