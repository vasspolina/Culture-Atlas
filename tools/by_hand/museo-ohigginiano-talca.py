"""Museo O'Higginiano y de Bellas Artes de Talca: the one-storey red Casa de la Independencia, tiled ranges round planted courts.

The outline is OpenStreetMap's (front 37 m on Calle 1 Norte). Esri's aerial picture agrees with it to about 1.5 m and shows
the whole roof: a front range, a wider middle range and a street range on Calle 2 Oriente with two inner wings between them,
round a small court, a paved court and a planted one, and a separate hipped pavilion to the north. Photographs on Flickr and
Wikimedia Commons show the portal under its own tiled gable, the stone column at the street corner and the side front's
small gable; most are from before the 2010 earthquake, the side front's is later.
From people beside the walls, good to about 0.4 m: the eaves (4.0 m), the column (3.1 m), the portal. The ridges (6.3 m,
the middle range 7.2 m) follow from the spans in the aerial picture at one slope of about 30 degrees. The pavilion's height
is an estimate. OpenStreetMap's 3 m is too low.

`along` runs down the front to the east from its west corner; `out` runs from it to Calle 1 Norte, south.
"""


def draw(h):
    s = h.site(94.2, -35.4260124, -71.6643172)
    p = []
    E, W, S, N = 94.2, 274.2, 184.2, 4.2
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(pts, eave, ridge, way):
        p.append([[s.ring(pts)], 3.7, ridge, round(ridge - eave, 2), 'skillion', way, 0])

    def ew(a0, a1, o0, o1, m, ridge, hw=0, he=0):       # a range running with the front: hw, he, its hips
        plane([(a0, o1), (a1, o1), (a1 - he, m), (a0 + hw, m)], 4.0, ridge, S)
        plane([(a0, o0), (a1, o0), (a1 - he, m), (a0 + hw, m)], 4.0, ridge, N)
        if hw:
            plane([(a0, o0), (a0, o1), (a0 + hw, m)], 4.0, ridge, W)
        if he:
            plane([(a1, o0), (a1, o1), (a1 - he, m)], 4.0, ridge, E)

    def ns(a0, a1, o0, o1, m, ridge, hn=0):             # a range running back from the front: hn, its north hip
        plane([(a0, o1), (a0, o0), (m, o0 + hn), (m, o1)], 4.0, ridge, W)
        plane([(a1, o1), (a1, o0), (m, o0 + hn), (m, o1)], 4.0, ridge, E)
        if hn:
            plane([(a0, o0), (a1, o0), (m, o0 + hn)], 4.0, ridge, N)
    # Walls.
    box(0, 37.2, -7.2, 0, 3.9)
    box(0.6, 36.9, -26.2, -14.4, 3.9)
    box(7.4, 17.6, -14.4, -7.2, 3.9)
    box(30.4, 37.2, -41.6, -7.2, 3.9)
    box(6.4, 17.0, -40.8, -26.2, 3.9)
    # Roofs: front range, middle range, street range, the two inner wings.
    ew(-0.6, 37.9, -7.4, 0.8, -3.6, 6.3, 4.4, 3.8)
    ew(0.2, 34.3, -26.6, -14.0, -20.5, 7.2, 0, 0)
    ns(29.9, 37.9, -42.0, 0.8, 34.1, 6.3)
    ns(6.9, 18.0, -20.0, -4.0, 13.6, 6.6)
    ns(5.9, 17.4, -41.2, -20.0, 12.0, 6.7, 5.0)
    # The small gable in the middle of the side front.
    plane([(38.1, -18.2), (34.3, -18.2), (34.3, -20.7), (38.1, -20.7)], 4.3, 5.8, S)
    plane([(38.1, -23.2), (34.3, -23.2), (34.3, -20.7), (38.1, -20.7)], 4.3, 5.8, N)
    # The wall that closes the planted court.
    box(17.0, 30.4, -41.6, -41.2, 3.0)
    # The portal: two pilasters, the lintel, the door set back, and its tiled gable.
    c = 23.8
    for a in (c - 1.75, c + 1.15):
        box(a, a + 0.6, 0, 0.4, 3.9)
        box(a - 0.1, a + 0.7, 0, 0.5, 0.7)
    box(c - 1.9, c + 1.9, 0, 0.45, 4.3, 3.9)
    box(c - 1.15, c + 1.15, 0, 0.1, 3.1)
    for k, way in ((-1, W), (1, E)):
        p.append([[s.ring([(c, 1.1), (c + k * 2.5, 1.1), (c + k * 2.5, -3.2), (c, -3.2)])], 4.1, 5.9, 1.6, 'skillion', way, 0])
    # The stone column at the street corner, on its block.
    box(36.7, 37.7, -0.4, 0.6, 0.9)
    p.append(h.part(s.circle(37.2, 0.1, 0.36, 12), 0.9, 2.8))
    box(36.75, 37.65, -0.35, 0.55, 3.1, 2.8)
    # The pavilion to the north: hipped to the west, gabled to the east.
    box(2.0, 12.8, -53.9, -43.4, 3.9)
    ew(1.7, 13.0, -54.2, -43.1, -48.9, 6.9, 5.2, 0)
    o = [s.ring([(0, 0), (37.2, 0), (37.2, -41.6), (12.8, -41.6), (12.8, -53.9), (2, -53.9), (2, -43.4), (6.4, -43.4), (6.4, -26.2),
                 (0.6, -26.2), (0.6, -14.4), (7.4, -14.4), (7.4, -7.2), (0, -7.2)]),
         s.box(17.6, 30.4, -14.4, -7.2), s.box(17.0, 30.4, -41.2, -26.2)]
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '###########',
            '###########',
            '...#...#...',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '...#.#.#...',
            '####.#.####']
    # Seen from the south-east, across the street corner.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
