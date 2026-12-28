"""The Miyagi Museum of Art, Sendai (Kunio Maekawa's office, 1981; Sato Churyo Memorial wing, 1990, by Koji Oune): low tiled blocks round
a colonnaded court, a taller block of galleries behind, and a wing that bends round a sliver of garden with a wall of glass.

Architects and years are the museum's own (pref.miyagi.jp/site/mmoa/architecture.html). The plan is OpenStreetMap's, which matches the aerial of
Japan's mapping agency. Heights are counted from the entrance square, 50.4 m above sea level by that agency's lidar. The top, 16.1 m, is
measured by Sendai's PLATEAU city model (2024), which gives the museum one block only; the others are worked out from how far each roof
leans in Esri's slanting satellite picture, scaled by that top: front blocks 6.9 m, galleries 13.5 m, memorial wing 8.2 m, north and east
terraces 5.5 m, within about a metre. Photographs (takada-arc.com, bijutsutecho.com, modernliving.jp, KentaSendai) show the front, the
court with its columns and the curved glass; the spacing of the columns and the size of the entrance recess are estimated. The ground drops about 6 m
behind, so the storey that shows on the north side is not drawn. Left out: the free-standing white pillars and the sculptures.
`along` runs east-north-east (69.4 degrees), `out` runs south-south-east, towards the entrance square.
"""

def draw(h):
    s = h.site(69.4, 38.2638, 140.85494)
    p = []
    def add(pts, top, base=0):
        p.append(h.part(s.ring(pts), base, top))
    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    # The block of galleries, its plant room and stair head, the lower ranges on its north and east.
    box(-24.8, 19.6, -42, -.8, 13.5)
    box(-9, 4, -27.2, -17.4, 16.1)
    box(19.6, 28, -27, -9.5, 8.2)
    box(19.6, 25.4, -22.8, -18, 14.6)
    add([(-11.6, -53.9), (32.6, -53.9), (32.6, -10.4), (19.6, -10.4), (19.6, -42), (-11.6, -42)], 5.5)
    # The front blocks round the court; towards the court their roof rests on columns.
    add([(19.6, -1.8), (19.6, -10.4), (55.7, -10.4), (55.7, -1.8)], 6.9)
    box(-8.5, 12, -.8, 2.4, 6.9)
    box(46.6, 65.2, -1.8, 2.4, 6.9)
    add([(-8.5, 2.4), (12, 2.4), (12, 34), (46.6, 34), (46.6, 2.4), (65.2, 2.4), (65.2, 30.2), (57.4, 30.2), (57.4, 35.2), (-8.5, 35.2)], 6.9)
    box(12, 46.6, -1.8, 2.6, 6.9, 4)
    for q in ((12, 16, 2.6, 34), (42.6, 46.6, 2.6, 34), (16, 42.6, 29.8, 34)):
        box(*q, 6.9, 4)
    for k in range(7):
        for a in (15.4, 43.2):
            p.append(h.part(s.circle(a, 4.6 + 4.3 * k, .4, 10), 0, 4))
    for k in range(1, 6):
        for q in (2, 30.4):
            p.append(h.part(s.circle(15.4 + 27.8 * k / 6, q, .4, 10), 0, 4))
    # The front wall with the entrance recess, and the block that stands forward of it.
    box(-8.5, 11, 35.2, 39.5, 6.9)
    box(11, 23.2, 35.2, 39.5, 6.9, 3.8)
    box(10.6, 23.2, 39.5, 40.7, 5, 3.8)
    for a in (15, 19):
        p.append(h.part(s.circle(a, 38.6, .4, 10), 0, 3.8))
    box(23.2, 57.4, 35.2, 54.6, 6.9)
    box(65.2, 77.3, -1.4, 14.1, 6.2)
    # The memorial wing, hollowed out by the curve of its glass wall.
    curve = [(-27.7, -41.8), (-30.5, -37.5), (-32.6, -33.4), (-34.8, -26.7), (-35.6, -18.7), (-34.9, -11.5), (-32.5, -3.7), (-29.1, 2.4), (-24.2, 7.8), (-19.6, 11.8), (-15.2, 14.8)]
    add([(-57, -45.7), (-24.8, -45.7), (-24.8, -41.8)] + curve + [(-56.6, 14.8)], 8.2)
    box(-28.2, -11.2, 14.8, 28.1, 7)
    add([(-15.2, 14.8), (-19.6, 11.8), (-8.5, 11.8), (-8.5, 14.8)], 4)
    o = [(-57, -45.7), (-24.8, -45.7), (-24.8, -42), (-11.6, -42), (-11.6, -53.9), (32.6, -53.9), (32.6, -10.4), (55.7, -10.4), (55.7, -1.8), (77.3, -1.4), (77.3, 14.1), (65.2, 14.1), (65.2, 30.2), (57.4, 30.2),
         (57.4, 54.6), (23.2, 54.6), (23.2, 39.5), (-8.5, 39.5), (-8.5, 14.8), (-11.2, 14.8), (-11.2, 28.1), (-28.2, 28.1), (-28.2, 14.8), (-56.6, 14.8)]
    court = [(16, 2.6), (16, 29.8), (42.6, 29.8), (42.6, 2.6)]
    mark = ['...###.....',
            '..#######..',
            '..#######..',
            '..#######..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(o), s.ring(court)], 'p': p, 'v': 325, 'g': mark}
