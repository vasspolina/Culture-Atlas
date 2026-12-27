"""Schloss Rohrau, Lower Austria: the castle that holds the Harrach family's collection.

Four ranges around a square court: a moated Renaissance castle of the Harrachs, who came to Rohrau in 1524, given its
present late Baroque look at the end of the 18th century (the castle's own history page). The entrance front, to the
east-north-east, has a stone portal with a balcony, columns and a clock in a pediment, reached by a bridge over the dry moat.

Measured: the plan from OpenStreetMap (way 132536504 and the court, 132536506); eaves 12 m and ridges 15.8 m, 18.2 m on the
wide garden range, from Austria's open 1 m lidar surface and terrain models (BEV, ALS).
Estimated: the portal, the clock gable (to 16.8 m), the chimneys' heights and the bridge, from photographs of the front.
The ground is drawn level: in truth the moat lies about 2 m below the castle. The outbuildings around the forecourt, with
the restaurant, are not drawn. Seen: entrance front, garden front across the pond, both corners between, an aerial view.

`along` runs south-south-east with the entrance front (bearing 152.5); `out` runs from that front, at 1.5, to the garden
front at 66.3.
"""


def draw(h):
    s = h.site(152.5, 48.0626, 16.852)
    part, box = h.part, s.box
    p = []

    def range_(a0, a1, o0, o1, top, eave=12):
        p.append([[box(a0, a1, o0, o1)], 0, top, top - eave, 'hipped', None, 0])

    # The four ranges, meeting in hips at the corners.
    range_(-26.5, 32.6, 1.5, 12.6, 15.8)
    range_(-25, 33, 48, 66.3, 18.2)
    range_(-26.3, -14.2, 1.5, 62, 15.8)
    range_(25.9, 32.8, 1.5, 62, 15.6)
    # The slight projection of the north range.
    p.append(part(box(-27, -25.8, 19, 49.3), 0, 12))
    # The portal: the arched ground floor, the balcony, four columns, the entablature, the clock under its pediment.
    m = 4.4
    p.append(part(box(.4, 8.4, -.8, 2), 0, 5.3))
    p.append(part(box(.1, 8.7, -1.2, -.8), 5.1, 6.3))
    for a in (.9, 2, 6.8, 7.9):
        p.append(part(s.circle(a, .5, .4, 10), 5.3, 11.2))
    p.append(part(box(.4, 8.4, 0, 2), 11.2, 12.4))
    p.append(part(box(m - 2.4, m + 2.4, .3, 4.6), 12.4, 15.4))
    p.append([[box(m - 2.8, m + 2.8, 0, 6.6)], 15.4, 16.8, 1.4, 'gabled', 152.5, 0])
    # The dormer over the passage on the court side.
    p.append([[box(m - 1.5, m + 1.5, 9.6, 12.8)], 11.5, 14, 1, 'gabled', 152.5, 0])
    # The bridge to the forecourt, with its parapets.
    turn = [(1.8, -.8), (6.6, -.8), (4.6, -14), (1.4, -24), (-3, -23.5), (.4, -13)]
    p.append(part(s.ring(turn), 0, .8))
    p.append(part(s.ring([(1.8, -.8), (2.3, -.8), (.9, -13), (.4, -13)]), .8, 1.7))
    p.append(part(s.ring([(6.1, -.8), (6.6, -.8), (4.6, -14), (4.1, -14)]), .8, 1.7))
    p.append(part(s.ring([(.4, -13), (.9, -13), (-2.5, -23.5), (-3, -23.5)]), .8, 1.7))
    p.append(part(s.ring([(4.1, -14), (4.6, -14), (1.4, -24), (.9, -24)]), .8, 1.7))
    # The chimneys, where the aerial view shows them.
    for x, y, top in ((115, 588, 19), (200, 515, 17.4), (323, 443, 17.4), (400, 423, 17.4), (470, 617, 17.4), (518, 655, 17.4),
                      (210, 778, 19.4), (197, 747, 19.4), (250, 825, 19), (135, 635, 19.4), (150, 545, 17.4)):
        a, o = s.of([16.852 + (x - 500) * .15 / s.k, 48.0626 + (500 - y) * .15 / 111320])
        p.append(part(box(a - .7, a + .7, o - .6, o + .6), 12.5, top))

    outer = s.ring([(-26.5, 1.5), (-25.9, 19), (-27, 19), (-26, 49.3), (-24.8, 49.3), (-24.2, 66.3), (33, 66.2), (32, 1.6),
                    (8.4, 1.5), (8.4, -.8), (.4, -.8), (.4, 1.6)])
    court = s.ring([(-13.4, 48), (-15, 12.6), (25.7, 12.6), (26.1, 48)])
    # The entrance front: the clock in its pediment over the portal, the long roof either side.
    mark = ['.....#.....',
            '....###....',
            '.###.#.###.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#...#.#...#',
            '#####.#####']
    return {'o': [outer, court], 'p': p, 'v': 228, 'g': mark}
