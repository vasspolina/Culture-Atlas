"""Old Government House Museum, Road Town, Tortola. Rebuilt in 1926 after the hurricane of 1924 (the museum's own site).

Measured: the plan, from Esri World Imagery; OpenStreetMap's outline of this house lies about 8 m too far north-west and is
too wide, while its outlines of the two buildings beside it fit the same picture, so the house is set where the imagery
shows it. From photographs (Flickr, the front; the museum's site, an aerial view from the east): white walls and flat
roofs, a front of two storeys with three arches on each between two square towers that stand a little forward and higher,
one more arch at the foot of the right tower, and a long south-east side running back past the main block. Estimated:
heights, from the front photograph's proportions. The new Government House, next door to the south, is not drawn.
`along` runs north-west with the front from its east corner, `out` runs north-east, forward; the front wall is out = 0.
"""


def draw(h):
    k = h.site(0).k
    s = h.site(322, 18.4155 + 20.8 / 111320, -64.6180 + 14.5 / k)
    part = h.part
    p = []
    F = 13.0
    A0, A1 = 3.7, 10.0                # the arcade between the towers
    # The body behind the galleries, the long side range, and the parapet round the roof.
    p.append(part(s.box(0, F, -17.5, -2.4), 0, 7.2))
    p.append(part(s.box(0, 5.8, -25, -17.5), 0, 7.2))
    for a0, a1, o0, o1 in ((0, 0.3, -25, -3.6), (F - 0.3, F, -17.5, -3.6), (5.8, F, -17.5, -17.2), (0, 5.8, -25, -24.7), (5.5, 5.8, -24.7, -17.5)):
        p.append(part(s.box(a0, a1, o0, o1), 7.2, 7.7))
    # The towers: the left one closed, the right one with an arch at its foot.
    p.append(part(s.box(0, A0, -3.8, 0.7), 0, 8.0))
    p.append(part(s.box(-0.15, A0 + 0.15, -3.95, 0.85), 7.6, 7.85))
    p.append(part(s.box(0.1, A0 - 0.1, -3.7, 0.6), 8.0, 9.3))
    p.append(part(s.box(A1, F, -3.8, 0.7), 3.4, 8.0))
    p.append(part(s.box(A1 - 0.15, F + 0.15, -3.95, 0.85), 7.6, 7.85))
    p.append(part(s.box(A1 + 0.1, F - 0.1, -3.7, 0.6), 8.0, 9.3))
    p.append(part(s.box(A1, A1 + 0.6, -3.8, 0.7), 0, 3.4))
    p.append(part(s.box(F - 0.6, F, -3.8, 0.7), 0, 3.4))
    # Two storeys of three arches: floors, piers, and the arches' shoulders in a step.
    p.append(part(s.box(A0, A1, -2.4, 0), 0, 0.5))
    p.append(part(s.box(A0, A1, -2.4, 0), 3.3, 3.8))
    p.append(part(s.box(A0, A1, -0.1, 0), 3.8, 4.6))
    p.append(part(s.box(A0, A1, -2.4, 0), 6.7, 7.2))
    p.append(part(s.box(A0, A1, -0.3, 0), 7.2, 7.7))
    step = (A1 - A0) / 3
    for lo, spring, top in ((0.5, 2.5, 3.3), (4.6, 5.9, 6.7)):
        for i in range(4):
            a = A0 + i * step
            p.append(part(s.box(max(A0, a - .22), min(A1, a + .22), -0.5, 0), lo, spring))
            p.append(part(s.box(max(A0, a - .5), min(A1, a + .5), -0.5, 0), spring, top))
    o = s.ring([(0, 0.7), (A0, 0.7), (A0, 0), (A1, 0), (A1, 0.7), (F, 0.7), (F, -17.5), (5.8, -17.5), (5.8, -25), (0, -25)])
    mark = ['###.....###',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.#.#',
            '###.#.#.#.#']
    return {'o': [o], 'p': p, 'v': 247, 'g': mark}
