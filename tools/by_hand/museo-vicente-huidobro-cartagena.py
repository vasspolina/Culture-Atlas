"""Museo Vicente Huidobro, Cartagena: the poet's low white country house under hipped corrugated roofs, with a glazed terrace on stilts.

Built early in the 20th century, a museum since April 2013 (Radio Cooperativa). OpenStreetMap maps it by name and
gives its place, its directions and the stepped terrace; Esri's aerial picture shows it 8 m further south and gives the
two roofs, the main one hipped at both ends (28 by 14.5 m), the lower wing 11 m long beside the court. The outline here is
the aerial picture's, set at OpenStreetMap's south corner. The terrace side comes from three visitors' photographs
(Wikimedia Commons, meer.com): two glazed bays with flat green canopies over a white lower storey, a balcony with stairs, then
the long wall. The court's corridor shows only in the museum's own event photographs.
The ground falls about a storey towards the terrace. The page's ground is flat, so heights are counted from the low side:
the wall round the court looks some 2.6 m taller than it is. Scaled from doors, good to about 0.6 m: terrace
floor 2.6 m, canopy 6.0 m, eaves 6.2 m. Estimated: the ridges (8.5 m, wing 6.8 m) and the wing's eaves (5.2 m).

`along` runs up the house to the north-east from its south corner; `out` runs from the court side to the south-east.
"""


def draw(h):
    s = h.site(44, -33.5546899, -71.5996302)
    p = []
    NE, SW, SE, NW = 44, 224, 134, 314
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(pts, base, eave, ridge, way):
        p.append([[s.ring(pts)], base, ridge, round(ridge - eave, 2), 'skillion', way, 0])
    # The main house: walls and a roof hipped at both ends.
    a1 = 29.0
    box(0.5, a1 - 0.5, -14.0, -0.5, 6.1)
    k, m = 6.8, -7.2
    plane([(0, 0), (a1, 0), (a1 - k, m), (k, m)], 5.9, 6.2, 8.5, SE)
    plane([(0, -14.5), (a1, -14.5), (a1 - k, m), (k, m)], 5.9, 6.2, 8.5, NW)
    plane([(0, 0), (0, -14.5), (k, m)], 5.9, 6.2, 8.5, SW)
    plane([(a1, 0), (a1, -14.5), (a1 - k, m)], 5.9, 6.2, 8.5, NE)
    # The lower wing beside the court, hipped at its far end, with a small flat block against it.
    b0, b1, f, m, k = 21.0, 29.0, 11.6, 25.0, 3.8
    box(b0 + 0.4, b1 - 0.4, -0.5, f - 0.4, 5.1)
    plane([(b0, -1), (b0, f), (m, f - k), (m, -1)], 4.9, 5.2, 6.8, SW)
    plane([(b1, -1), (b1, f), (m, f - k), (m, -1)], 4.9, 5.2, 6.8, NE)
    plane([(b0, f), (b1, f), (m, f - k)], 4.9, 5.2, 6.8, SE)
    box(28.6, 30.6, 5.0, 9.0, 5.0)
    # The terrace: a lower storey, the floor, the glazed bays, their canopies.
    bays = [(19.5, 26.3, -20.7), (14.3, 19.5, -17.4)]
    box(20.3, 26.0, -20.2, -14.0, 2.4)
    box(16.8, 19.5, -16.6, -14.0, 2.4)
    for a0, a1, o in bays:
        box(a0, a1, o, -14.0, 2.7, 2.4)
        box(a0 - 0.4, a1 + 0.4, o - 0.4, -14.0, 6.0, 5.3)
    box(19.7, 26.1, -20.5, -14.0, 5.3, 2.7)
    box(16.8, 19.7, -17.1, -14.0, 5.3, 2.7)
    # The posts, down to the ground, and the balcony's rail.
    for a, o in ((14.5, -17.2), (16.9, -17.2), (19.6, -20.5), (22.9, -20.55), (26.1, -20.5)):
        box(a - 0.12, a + 0.12, o - 0.12, o + 0.12, 5.3)
    box(14.3, 16.8, -17.4, -17.3, 3.7, 2.7)
    # Two windows in the long wall.
    for a in (4.5, 9.5):
        box(a - 0.6, a + 0.6, -14.15, -14.0, 4.9, 3.6)
    # The stairs from the balcony.
    for i in range(6):
        box(14.3 - 0.65 * (i + 1), 14.3 - 0.65 * i, -16.4, -14.9, round(2.6 - 0.42 * i, 2))
    o = [s.ring([(0.5, -0.5), (21.4, -0.5), (21.4, 11.2), (28.6, 11.2), (28.6, -14), (26.3, -14), (26.3, -20.7), (19.5, -20.7),
                 (19.5, -17.4), (14.3, -17.4), (14.3, -14), (0.5, -14)])]
    mark = ['......####.',
            '.....######',
            '###########',
            '###########',
            '#..#..#####',
            '#..#..##.##',
            '#..#..#####',
            '###########',
            '.##..#.....',
            '.##..#.....']
    # Seen from the west-north-west, with the terrace on the left.
    return {'o': o, 'p': p, 'v': 110, 'g': mark}
