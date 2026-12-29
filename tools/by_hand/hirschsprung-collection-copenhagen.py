"""The Hirschsprung Collection, Copenhagen, by H.B. Storck (begun 1908, opened 1911).

A long low stone house in two tiers: a skirt of low roof all round, a raised top-lit middle under a hipped roof, and a
taller gabled entrance bay on the street. A wing of the same width runs out at the back toward the park.

Plan: OpenStreetMap's outline. Heights: read off Storck's own drawing of the street front (on the museum's site), scaled so
that its length is the mapped 45.6 m; they agree with photographs of the finished front. The depth of the raised middle and
the wing's gabled roof were read off a satellite picture; the wing was not seen from the ground and its height is taken as
that of the entrance bay, since one ridge runs through both.

`along` runs north-east with the street front, `out` south-east, away from Stockholmsgade into the park.
"""


def draw(h):
    b = 57
    s = h.site(b, 55.6899, 12.57747)
    part, box = h.part, s.box
    a0, a1, o0, o1 = -21.4, 24.2, -9.8, 8.0
    outer = s.ring([(a0, o0), (-2.8, o0), (-2.8, -11.6), (5.2, -11.6), (5.2, o0), (a1, o0), (a1, o1), (5.2, o1), (5.2, 14.3),
                    (-2.8, 14.3), (-2.8, o1), (a0, o1)])
    p = []
    # The low tier with its skirt of roof, and the raised middle standing out of it.
    p.append(part(box(a0, a1, o0, o1), 0, 8.5, 3.0, 'hipped'))
    p.append(part(box(a0 + 4.7, a1 - 4.7, -4.9, 3.1), 5.5, 10.2, 2.2, 'hipped'))
    # The entrance bay and the wing behind, under one ridge.
    bay = part(box(-2.8, 5.2, -11.6, 14.3), 0, 10.0, 1.9, 'gabled')
    bay[5] = b
    p.append(bay)
    # The ornament on the gable, the steps and their two side blocks.
    p.append(part(box(.8, 1.6, -11.6, -11.1), 9.6, 11.2))
    for i, o in enumerate((-14.4, -13.9, -13.4)):
        p.append(part(box(-1.4, 3.8, o, -11.6), .35 * i, .35 * (i + 1)))
    p.append(part(box(-2.8, -1.4, -13.9, -11.6), 0, 1.1))
    p.append(part(box(3.8, 5.2, -13.9, -11.6), 0, 1.1))

    # Its mark: the gabled entrance between the two low wings.
    mark = ['.....#.....',
            '....###....',
            '.#########.',
            '....#.#....',
            '###########',
            '#.#.###.#.#',
            '#####.#####',
            '#####.#####']
    # From Stockholmsgade, looking south-east.
    return {'o': [outer], 'p': p, 'v': 132, 'g': mark}
