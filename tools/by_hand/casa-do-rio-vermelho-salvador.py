"""Casa do Rio Vermelho, the house of the writers Jorge Amado and Zélia Gattai, Rua Alagoinhas 33, Salvador.

A low white house under one long hipped roof of clay tiles, with deep eaves over the garden; a second block on the
east side stands a little higher and has a tiled lean-to in front of it, beside a pond with a raised rim. From
photographs of the pond court and of the garden side (Flickr, Melhores Destinos) and five dated satellite pictures.

Measured on the satellite pictures and OpenStreetMap's outline, to about a metre: the plan of every roof, the ridge,
the lean-to and the pond. Estimated from the photographs against doors and people: all heights (eaves 2.7 m, ridge
5.9 m, wall over the lean-to 5.0 m). The west edge is under trees. The stone wall and gate on the street are left
out: no picture places them.

`along` runs east, `out` south; zero is the north-west corner of the roof.
"""


def draw(h):
    s = h.site(94.6, -13.007633, -38.489851)
    part = h.part
    p = []
    # The long house: walls set back under the eaves, and the roof, lower at its southern end.
    p.append(part(s.box(0.9, 13.4, 0.9, 27.8), 0, 2.7))
    p.append(part(s.box(0, 14.3, 0, 23.8), 2.5, 5.9, 3.3, 'hipped'))
    p.append(part(s.box(0, 14.3, 19.0, 28.9), 2.5, 5.0, 2.4, 'hipped'))
    # The east block, its south wall standing over the lean-to.
    p.append(part(s.box(14.3, 22.8, 0.3, 9.6), 0, 5.0, 0))
    p.append(part(s.box(14.0, 23.0, 0, 9.6), 4.6, 5.8, 1.0, 'hipped'))
    p.append(part(s.box(14.3, 22.8, 9.6, 9.9), 0, 5.3))
    # The lean-to: posts and wall behind the deep eave, and its roof falling to the pond.
    p.append(part(s.box(14.3, 22.6, 9.6, 14.2), 0, 2.6))
    roof = part(s.box(14.0, 22.9, 9.6, 15.9), 2.5, 4.1, 1.5, 'skillion')
    roof[5] = 184.6
    p.append(roof)
    # The pond with its raised rim, and the plants on its island.
    c, m = 18.9, 20.4
    for a0, a1, o0, o1 in ((-3.4, 3.4, -3.2, -2.7), (-3.4, 3.4, 2.7, 3.2), (-3.9, -3.4, -2.7, 2.7), (3.4, 3.9, -2.7, 2.7)):
        p.append(part(s.box(c + a0, c + a1, m + o0, m + o1), 0, 0.6))
    p.append(part(s.circle(c, m, 1.1, 12), 0, 0.4))
    o = s.ring([(0, 0), (22.9, 0), (22.9, 15.9), (14.3, 15.9), (14.3, 28.9), (0, 28.9)])
    # Its mark: the long tiled roof with the higher block and its lean-to.
    mark = ['...######..',
            '..########.',
            '.##########',
            '###########',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '.#########.',
            '...........',
            '..#######..',
            '.#.......#.',
            '..#######..']
    return {'o': [o], 'p': p, 'v': 328, 'g': mark}
