"""Landesmuseum Wuerttemberg in the Altes Schloss, Stuttgart (14th-century castle; rebuilt as a four-winged Renaissance
palace from 1553 by Aberlin Tretsch, court arcades from 1557, west tower 1572, south tower 1686; burnt out in 1931 and
in 1944, rebuilt to 1969).

OpenStreetMap outlines the castle well (relation 22988, 'Altes Schloss': the four wings round the arcaded court, the
three round towers, the domed octagon on the south-west side, two stair turrets in the court and the low block in front
of the Karlsplatz wing), but every height there is estimated from levels. The outline is kept here and the heights
come from photographs on Wikimedia Commons: an aerial view from the east (2018), views from Karlsplatz, Schlossplatz and
Schillerplatz, and the arcade court. No height is published; all are estimates, scaled from the mapped tower diameters
(south tower 16.7 m, east tower 14.8 m): the two big towers about 29 m to the cornice under conical roofs, the
Karlsplatz wing about 22 m to the eaves with a steep roof to about 34 m, the other three wings about 20 m under roofs of
8 to 9 m, the flat-roofed block in front of the Karlsplatz wing about 15 m.

`along` runs north-north-east (bearing 28) with the Karlsplatz facade, from the south tower to the east tower; `out`
runs east-south-east, toward Karlsplatz. The court lies between along -25 and 24 and out -30 and -6.
"""


def draw(h):
    s = h.site(28, 48.77697, 9.17962)
    part = h.part
    outline = [[[9.179391, 48.777477], [9.179809, 48.77727], [9.179755, 48.777217], [9.179919, 48.77713],
                [9.179952, 48.77714], [9.179975, 48.777142], [9.180017, 48.777136], [9.18004, 48.777127],
                [9.180058, 48.777116], [9.180072, 48.777099], [9.180077, 48.777083], [9.180074, 48.777057],
                [9.180064, 48.777042], [9.180046, 48.777027], [9.180086, 48.777012], [9.179933, 48.776827],
                [9.179811, 48.776871], [9.179664, 48.776693], [9.179688, 48.776683], [9.179709, 48.776668],
                [9.179725, 48.776647], [9.179729, 48.776614], [9.179723, 48.776598], [9.1797, 48.776573],
                [9.179664, 48.776556], [9.179642, 48.776551], [9.179588, 48.776551], [9.179556, 48.776559],
                [9.179533, 48.776572], [9.179516, 48.776587], [9.179503, 48.77661], [9.179502, 48.776636],
                [9.179511, 48.776656], [9.179365, 48.776728], [9.179322, 48.776693], [9.179186, 48.776756],
                [9.179169, 48.776741], [9.179121, 48.776734], [9.179082, 48.776752], [9.179078, 48.776785],
                [9.179093, 48.7768], [9.178907, 48.776888], [9.178876, 48.776872], [9.178844, 48.776869],
                [9.178821, 48.776874], [9.178804, 48.776881], [9.178785, 48.776902], [9.178787, 48.77693],
                [9.178809, 48.77695], [9.17884, 48.776959], [9.178871, 48.776958], [9.178887, 48.776953],
                [9.179135, 48.777212], [9.179156, 48.777239], [9.179391, 48.777477]],
               [[9.179454, 48.777274], [9.179597, 48.777197], [9.179499, 48.777103], [9.179533, 48.777094],
                [9.179442, 48.776978], [9.179512, 48.776949], [9.179413, 48.776831], [9.179421, 48.776789],
                [9.179388, 48.776802], [9.179396, 48.776819], [9.17914, 48.77694], [9.179139, 48.776954],
                [9.179326, 48.777174], [9.179434, 48.777274], [9.179454, 48.777274]]]
    p = []
    # The Karlsplatz wing (south-east), the tallest, with its steep hipped roof between the two big towers.
    p.append(part(s.box(-34, 27, -7, 18), 0, 34, 12, 'hipped'))
    # The arcade gallery on the court side of its north-eastern half.
    p.append(part(s.box(-5, 22, -14, -7), 0, 15))
    # The flat-roofed block standing out in front of it toward Karlsplatz.
    p.append(part(s.box(-3, 20, 17, 28), 0, 15))
    # The Planie wing (north-east), its outer face slanting with the mapped outline.
    p.append(part(s.ring([(22, -42), (42, -41), (36, -3), (22, -5)]), 0, 29, 9, 'hipped'))
    # The Schillerplatz wing (north-west), narrow, with the arcades on its court side.
    p.append(part(s.box(-30, 23, -44, -29), 0, 28, 8, 'hipped'))
    # The Schlosskirche wing (south-west).
    p.append(part(s.box(-36, -24, -42, -6), 0, 29, 9, 'hipped'))
    # The three round towers: south (Karlsplatz) and east (Schlossplatz) under broad cones, the smaller west one.
    p.append(part(s.circle(-34.1, 17.5, 8.4), 0, 36.5, 7.5, 'cone'))
    p.append(part(s.circle(21.9, 17.3, 7.4), 0, 36, 7, 'cone'))
    p.append(part(s.circle(-32.1, -46.6, 5.0), 0, 30, 7, 'cone'))
    # The octagon with the copper dome on the south-west side.
    p.append(part(s.circle(-35.8, -21.6, 4.5, 8), 0, 22, 5, 'dome'))
    # The two stair turrets in the court corners, with copper cupolas (the clock turret at the west corner).
    p.append(part(s.circle(-21.7, -33.5, 2.6, 12), 0, 31, 4, 'dome'))
    p.append(part(s.circle(27.3, -29.9, 2.3, 12), 0, 29, 3.5, 'dome'))
    # Its mark: the Karlsplatz front, the long roof between the two round towers with their cones.
    mark = ['.#.......#.',
            '###.....###',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from Karlsplatz, looking west-north-west at the front with the two towers.
    return {'o': outline, 'p': p, 'v': 290, 'g': mark}
