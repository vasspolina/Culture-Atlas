"""W.E.B. Du Bois Memorial Centre, Accra: the bungalow where Du Bois lived, now the museum, and the mausoleum beside it.

A long white house on a high plinth under a low hipped sheet roof, its screened veranda pushed forward beside the front
stair; to the south-east a small many-sided tomb pavilion under a low pointed roof, reached by a flat canopy; between
them the bust on its marble pillar.
Seen: the house front from the lawn and close by, the pavilion behind the bust (Flickr), and Esri World Imagery.
Measured: both outlines are OpenStreetMap's and fit the imagery; the bust is placed from the imagery.
Estimated: heights: eaves 3.9 m from the stair's eight risers and the people in the photograph, ridge 6.4 m; the pavilion
2.8 m to its eaves and 4.7 m to its point. The back of the house is under trees and drawn plain.
Left out: the administration house, the restaurant and the newer grey roof to the south; and the planned museum complex,
which is not built.
`along` runs with the house front from west to east, `out` towards the lawn (south-south-west).
"""


def draw(h):
    s = h.site(112, 5.5821, -0.1710)
    p = []

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape='', fall=None):
        p.append([[s.box(a0, a1, o0, o1)], z0, z1, roof, shape, fall, 0])

    box(-41, -4.7, -15.4, -6.3, 0, 3.8)                 # walls, then the roof with its overhang
    box(-41.6, -4.1, -16, -5.8, 3.8, 6.4, 2.5, 'hipped')
    box(-22.5, -4.6, -18.4, -15.4, 0, 3.7, .7, 'skillion', 22)
    box(-19.8, -15, -20.9, -18.4, 0, 3, .4, 'skillion', 22)
    # The veranda: plinth and parapet, posts, its roof carried down from the house, the stair at its east end.
    box(-18.4, -11.2, -6.3, -3.6, 0, 2.2)
    for a in (-18.4, -16, -13.6, -11.5):
        box(a, a + .3, -3.9, -3.6, 2.2, 3.4)
    box(-9.7, -9.4, -6.3, -3.6, 0, 3.4)
    box(-18.6, -9.2, -5.8, -3.2, 3.4, 3.9, .45, 'skillion', 202)
    for i in range(4):
        box(-11.2, -9.7, -6.3, -3.6 - .65 * i, round(.35 * i, 2), round(.35 * (i + 1), 2))

    # The mausoleum, in its own frame.
    e, n = 7.3, -1.8
    t = h.site(0, 5.5821, -0.1710)
    p.append(h.part(t.circle(n, e, 5.9, 8), 0, .4))
    p.append(h.part(t.circle(n, e, 4.4, 8), .4, 2.8))
    p.append(h.part(t.circle(n, e, 5.7, 8), 2.8, 4.7, 1.8, 'pyramidal'))
    way = [(1.5, -3.6), (3.9, -2.5), (1.7, 2.3), (-.9, 1.7)]
    p.append(h.part(t.ring(way), 2.4, 2.7))
    for a, o in ((1.6, -3.1), (3.4, -2.3)):
        p.append(h.part(t.box(a - .15, a + .15, o - .15, o + .15), 0, 2.4))
    # The bust on its pillar.
    a, o = -.5, -12
    p.append(h.part(t.box(a - 1, a + 1, o - 1, o + 1), 0, .4))
    p.append(h.part(t.box(a - .4, a + .4, o - .4, o + .4), .4, 2.3))
    p.append(h.part(t.circle(a, o, .25, 8), 2.3, 2.9, .3, 'dome'))
    house = s.ring([(-41.4, -15.6), (-22.5, -15.6), (-22.5, -18.6), (-19.8, -18.6), (-19.8, -20.9), (-15, -20.9), (-15, -18.6), (-4.3, -18.6),
                    (-4.3, -6), (-9.4, -6), (-9.4, -3.5), (-18.4, -3.5), (-18.4, -6), (-41.4, -6)])
    # The long hipped roof, the veranda and stair, and the bust before it.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#....#.#..#',
            '#.##.#.#..#',
            '######.#.##',
            '######.####',
            '#####..####']
    return {'o': [house, t.circle(n, e, 5.9, 8)], 'p': p, 'v': 28, 'g': mark}
