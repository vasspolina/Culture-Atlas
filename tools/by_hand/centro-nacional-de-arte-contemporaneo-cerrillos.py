"""Centro Nacional de Arte Contemporaneo Cerrillos: Santiago's old airport terminal, with its control tower and round porch.

Architects Juan Mena and Adolfo Ruiz, 1937; enlarged by Iris Valenzuela in 1957; made an art centre by Eliash Arquitectos, built
2015-2016 (ARQA, 2020). The outline is OpenStreetMap's and Esri's aerial picture agrees with it to about 1 m. The masses come
from fifteen photographs of all sides but the south-west. No height is published: they are scaled from the mapped lengths in views from
the park and the forecourt, good to about 1.5 m (hall 11.8 m, control tower 17 m, porch and garden pavilion about 6 m).

`along` runs north-east to the round porch, `out` south-east to the park.
"""


def draw(h):
    s = h.site(30.6, -33.495022, -70.704242)
    p = []

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    # The hall: white below, green metal above, under a low roof.
    flat(s.box(-25.8, 33.8, -5.9, 8.0), 7.4)
    flat(s.box(-25.8, 32.6, -5.4, 8.0), 11.2, 7.4)
    p.append(h.part(s.box(-25.8, 32.6, -5.4, 8.0), 11.2, 11.8, 0.6, 'hipped'))
    # The full-height offices at the south-west end.
    flat(s.box(-25.8, -10.7, -6.2, -5.4), 11.2)
    # The entrance front: a white block over a deep porch, its stair, and the walls of ceramic condors on both sides.
    flat(s.box(-7.8, 16.0, -11.5, -5.4), 8.2, 5.4)
    flat(s.box(-7.8, -3.0, -11.5, -5.4), 5.4)
    flat(s.box(11.2, 16.0, -11.5, -5.4), 5.4)
    flat(s.box(-3.0, 11.2, -11.5, -5.4), 1.7)
    for i in range(4):
        flat(s.box(-4.4, 12.6, -13.5 + 0.5 * i, -11.5), 0.4 * (i + 1))
    flat(s.box(16.0, 33.8, -8.0, -5.4), 5.6)
    flat(s.box(-10.7, -7.8, -8.1, -5.4), 5.6)
    # The round porch: solid foot, columns, glass room, and the wide flat roof.
    flat(s.box(33.8, 37.2, -5.5, 4.9), 2.1)
    flat(s.arc(37.2, -0.3, 0.01, 5.3, -90, 90), 2.1)
    flat(s.box(33.8, 37.4, -3.4, 2.8), 5.3, 2.1)
    for a, o in ((38.6, -5.0), (41.1, -3.3), (42.0, -0.3), (41.1, 2.7), (38.6, 4.4)):
        flat(s.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), 5.3, 2.1)
    flat(s.box(33.8, 37.2, -6.0, 5.4), 6.0, 5.3)
    flat(s.arc(37.2, -0.3, 0.01, 5.8, -90, 90), 6.0, 5.3)
    # The park side: a low wing, the link under the tower, and the glazed pavilion with a terrace on its roof.
    flat(s.box(-25.8, -10.5, 8.0, 22.1), 4.5)
    flat(s.box(-10.5, -3.0, 8.0, 20.5), 4.5)
    flat(s.box(-3.0, 14.3, 8.0, 22.1), 1.2)
    flat(s.box(-3.0, 14.3, 8.0, 18.5), 5.1, 1.2)
    flat(s.box(-3.4, 14.8, 8.0, 22.6), 5.7, 5.1)
    for a in (-2.8, 2.8, 8.4, 14.0):
        flat(s.box(a - 0.2, a + 0.2, 22.0, 22.4), 5.1)
    # The control tower: shaft, balcony, upper room, open lookout and its wide roof.
    c, d = -6.8, 11.6
    sq = lambda w: s.box(c - w, c + w, d - w, d + w)
    flat(sq(2.8), 10.6)
    flat(sq(4.1), 10.9, 10.6)
    flat(sq(2.5), 13.8, 10.9)
    flat(sq(2.8), 14.1, 13.8)
    for i in (-2.3, 2.3):
        for j in (-2.3, 2.3):
            flat(s.box(c + i - 0.2, c + i + 0.2, d + j - 0.2, d + j + 0.2), 16.5, 14.1)
    flat(sq(3.7), 17.0, 16.5)
    outline = [(-25.8, 22.1), (14.3, 22.1), (14.3, 8.0), (33.8, 8.0), (33.8, 5.0), (37.2, 5.0), (40.9, 3.5), (42.5, -0.3), (40.9, -4.1),
               (37.2, -5.6), (33.8, -5.6), (33.8, -8.0), (16.0, -8.0), (16.0, -11.5), (-7.8, -11.5), (-7.8, -8.1), (-10.7, -8.1),
               (-10.7, -6.2), (-25.8, -6.2)]
    mark = ['..#####....',
            '...#.#.....',
            '..#####....',
            '...###.....',
            '...###.....',
            '.#########.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the park.
    return {'o': [s.ring(outline)], 'p': p, 'v': 285, 'g': mark}
