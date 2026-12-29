"""Dadiani Palaces Museum, Zugdidi: the Queen's Palace, the crenellated neo-Gothic house in the park beside the cathedral
(begun 1873, according to the National Parliamentary Library of Georgia).

An entrance block with two domed turrets projects at the west end of the park front; a two-storey crenellated wing runs
east from it, with small gables over its bays; behind its east end stands a taller plain block with a round turret on the
north-east corner, and a long tiled wing runs north from the entrance block.

Measured: the plan, from OpenStreetMap (relation 22786889), checked against Esri's aerial view. Its narrow entrance block
(7.6 m) is widened to 9.5 m and the front of the wing is drawn in one plane, as the photographs show.
Estimated: every height, scaled in three photographs from people and the mapped lengths: battlements 11.8 m on the wing,
13 m on the entrance block and the east block, turret tops 17 m. The north wing is seen only end-on and from above.
Seen: the park front (four views), the east side, an aerial view. The second palace of the family is not drawn.

`along` runs east-north-east with the park front (bearing 80), `out` runs into the park, to the south.
"""


def draw(h):
    s = h.site(80.1, 42.5122, 41.87398)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    def crenels(a0, a1, o0, o1, z, n, tall=.9):
        """n merlons along the longer side of a thin strip of wall."""
        for i in range(n):
            t0, t1 = (i + .22) / n, (i + .78) / n
            if a1 - a0 > o1 - o0:
                p.append(part(box(a0 + (a1 - a0) * t0, a0 + (a1 - a0) * t1, o0, o1), z, z + tall))
            else:
                p.append(part(box(a0, a1, o0 + (o1 - o0) * t0, o0 + (o1 - o0) * t1), z, z + tall))

    # The entrance block and its two domed octagonal turrets.
    w0, w1 = -21.3, -11.8
    p.append(part(box(w0, w1, -.5, 21), 0, 12.1))
    crenels(w0 + 1.4, w1 - 1.4, 20.4, 21, 12.1, 5)
    crenels(w0, w0 + .6, 0, 19.6, 12.1, 6)
    for a in (w0 + .6, w1 - .6):
        p.append(part(s.circle(a, 20.6, 1.1, 8), 0, 14.4))
        p.append(part(s.circle(a, 20.6, 1.3, 8), 14.4, 15.2))
        roof(s.circle(a, 20.6, 1.1, 16), 15.2, 17, 1.8, 'dome')
    m = (w0 + w1) / 2
    p.append(part(box(m - 1.5, m + 1.5, 20.4, 21.1), 12.1, 13.8))
    p.append(part(box(m - .7, m + .7, 20.4, 21.1), 13.8, 14.8))
    p.append(part(box(m - 2.6, m + 2.6, 21, 23.4), 0, .8))
    # The wing along the park, its roof behind the battlements, the gables over the bays, and the balcony.
    p.append(part(box(w1, -9, 2.7, 13), 0, 10.9))
    p.append(part(box(-9, 17.1, 2.7, 15.5), 0, 10.9))
    roof(box(-11.8, 16.3, 3.4, 14.6), 10.9, 12.4, 1.5, 'gabled')
    crenels(-9, 17.1, 14.9, 15.5, 10.9, 10)
    crenels(16.5, 17.1, 3.4, 14.4, 10.9, 4)
    for a, g in ((-2.7, 14), (10.4, 13)):
        p.append(part(box(a - 1.7, a + 1.7, 14.9, 15.6), 10.9, g - 1))
        p.append(part(box(a - .8, a + .8, 14.9, 15.6), g - 1, g))
    for a in (-9, 4, 17):
        p.append(part(s.circle(a, 15.4, .4, 8), 0, 13.1))
    p.append(part(box(-7.6, 3, 15.5, 16.6), 4.7, 5.8))
    for a in (2, 10):
        p.append(part(box(a - .9, a + .9, 6, 7.4), 11.5, 13.6))
    # The taller plain block behind its east end, with the round turret on the corner.
    p.append(part(box(9.6, 19.5, -12.3, 2.7), 0, 11.9))
    p.append(part(box(9.6, 19.5, -12.3, -4), 11.9, 12.5))
    crenels(18.9, 19.5, -11.4, -4, 12.5, 4)
    p.append(part(s.circle(19.2, -12.1, 1.5, 12), 0, 14.6))
    p.append(part(s.circle(19.2, -12.1, 1.8, 12), 14.6, 16))
    # The lower part in the angle of the court.
    p.append(part(box(-8, 4, -8.9, 2.7), 0, 8.4))
    roof(box(-8, 4, -8.9, 2.7), 8.4, 9.8, 1.4, 'hipped')
    # The long north wing, with its gallery on the court.
    p.append(part(box(-18.8, -9.4, -37.2, -.5), 0, 9))
    p.append(part(box(-9.4, -7.2, -37.2, -9), 0, 4.6))
    roof(box(-19.3, -8.2, -37.7, -.5), 9, 11, 2, 'gabled')

    outline = s.ring([(w0, 21), (w1, 21), (w1, 13), (-9, 13), (-9, 15.5), (17.1, 15.5), (17.1, 2.7), (19.5, 2.7), (19.5, -10.6),
                      (20.6, -12.1), (19.2, -13.6), (17.8, -12.3), (9.6, -12.3), (9.6, -6), (4, -6), (4, -8.9), (-7.2, -8.9),
                      (-7.2, -37.2), (-18.8, -37.2), (-18.8, -.5), (w0, -.5)])
    # The park front: the two domed turrets and the gate at the left, the crenellated wing to the right.
    mark = ['#..#.......',
            '#..#.......',
            '####..#....',
            '#####.#.#.#',
            '###########',
            '#..########',
            '####.#.#.#.',
            '###########',
            '#..#.#.####',
            '#..#.#.####']
    return {'o': [outline], 'p': p, 'v': 12, 'g': mark}
