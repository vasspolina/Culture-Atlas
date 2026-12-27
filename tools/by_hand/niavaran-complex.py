"""Niavaran Complex, Tehran: the Niavaran Palace, the Ahmad Shahi Pavilion and the Sahebqaraniyeh Palace in one garden.

The outlines are OpenStreetMap's, checked against Esri's aerial picture; what stands on them is from photographs
(Flickr): the palace's south and entrance fronts, the pavilion's front, the long front of Sahebqaraniyeh, and the arcade
of the gallery that runs north from it. The heights are estimates scaled from the mapped widths: the palace about 12.5 m
to its flat roof, the pavilion about 11 m, Sahebqaraniyeh 8 m to the eaves of its wings and 18 m to the point of its
gable. The library and private cinema east of the palace were seen only from above and their heights are guesses. The
car museum, the Jahan-Nama museum and the service buildings are left out.
In each frame `out` runs to the right of `along`: the palace's `along` runs north (bearing 13), the other two's east.
"""


def draw(h):
    p, part = [], h.part
    # The palace: a stone block under one broad flat roof that reaches out over a row of tall columns to the south.
    s = h.site(13, 35.8118, 51.4733)
    p.append(part(s.box(-32.5, 34.5, -22.5, 24.8), 0, 1.3))
    p.append(part(s.box(-25.5, 32.5, -20.5, 22.8), 1.3, 11.3))
    p.append(part(s.box(-30, -25.5, -20.5, -12.5), 1.3, 11.3))
    p.append(part(s.box(-30, -25.5, 14.8, 22.8), 1.3, 11.3))
    for i in range(7):
        o = -10.2 + i * 3.8
        p.append(part(s.box(-30, -29.2, o - 0.4, o + 0.4), 1.3, 11.3))
    p.append(part(s.box(-32.5, 34.5, -22.5, 24.8), 11.3, 12.5))
    p.append(part(s.box(-1, 13, -6, 9), 12.5, 14.0, 1.0, 'gabled'))
    p.append(part(s.box(6, 26, 13, 21.5), 12.5, 13.8, 0.9, 'gabled'))
    p.append(part(s.box(-3.1, 19.4, 26.4, 35.0), 0, 6.0))
    p.append(part(s.ring([(-3.3, 58.5), (-4.6, 38.7), (17.1, 37.3), (18.3, 57.2)]), 0, 7.5))
    p.append(part(s.box(3, 11, 44, 52), 7.5, 9.0))
    o1 = s.ring([(-32.5, -22.5), (34.5, -22.5), (34.5, 24.8), (19.4, 26.4), (19.4, 35), (17.1, 37.3), (18.3, 57.2), (-3.3, 58.5), (-4.6, 38.7),
                 (-3.1, 35), (-3.1, 24.8), (-32.5, 24.8)])
    # The Ahmad Shahi Pavilion: brick below, an open white gallery above between two many-sided bays.
    a = h.site(100, 35.81185, 51.47234)
    ring = [(-9.0, 10.5), (-12.1, 7.4), (-11.7, -9.9), (9.5, -9.9), (9.8, 2.9), (9.6, 7.4), (6.8, 10.8), (3.4, 10.6), (1.3, 8.1), (-4.2, 8.0), (-5.7, 10.1)]
    p.append(part(a.ring(ring), 0, 5.2))
    p.append(part(a.box(-9.5, 7.6, -8, 3.4), 5.2, 9.4))
    for x, y in ((-8.8, 9.9), (-11.4, 7.1), (-11.4, 2.6), (-5.9, 9.5), (-3.9, 7.5), (1.0, 7.5), (3.6, 10.0), (6.5, 10.2), (9.0, 7.1), (9.1, 2.6)):
        p.append(part(a.circle(x, y, 0.3, 8), 5.2, 9.4))
    p.append(part(a.ring([(x * 1.05, y * 1.05) for x, y in ring]), 9.4, 10.1))
    p.append(part(a.box(-10.8, 8.6, -9, 7), 10.1, 11.2, 1.1, 'hipped'))
    # Sahebqaraniyeh: two long low wings, square ends, and a tall gabled middle.
    q = h.site(104, 35.8105, 51.4721)

    def gable(ring, base, top, roof, down):
        r = part(ring, base, top, roof, 'gabled')
        r[5] = down
        return r

    p.append(gable(q.box(-24, -6.8, -4.0, 13.7), 0, 11.3, 3.3, 194))      # the bearing is the way the roof falls
    p.append(gable(q.box(7.6, 25, -4.9, 12.7), 0, 11.3, 3.3, 194))
    p.append(gable(q.box(-34, -24, -5.7, 16.2), 0, 10.6, 2.6, 104))
    p.append(gable(q.box(25, 34.7, -7.0, 14.5), 0, 10.6, 2.6, 104))
    p.append(gable(q.box(-6.9, 7.6, -6.4, 15.3), 0, 18.0, 5.0, 104))
    p.append(part(q.box(34.7, 37.1, 0.6, 5.5), 0, 6.0))
    # the arcaded gallery north of its west end
    arm = q.ring([(-25.5, -9.8), (-35.0, -8.6), (-37.3, -62.2), (-28.0, -62.4)])
    p.append(part(arm, 0, 7.2, 2.0, 'gabled'))
    p.append(part(q.box(-34, -25.5, -9.4, -5.7), 0, 5.0))
    o3 = q.ring([(-34, 16.2), (-34, -5.7), (-35, -8.6), (-37.3, -62.2), (-28, -62.4), (-25.5, -9.8), (-24, -4), (-6.9, -4), (-6.9, -6.4), (7.6, -6.4), (7.6, -4.9),
                 (25, -4.9), (25, -7), (34.7, -7), (34.7, 14.5), (25, 14.5), (25, 12.7), (7.6, 12.7), (7.6, 15.3), (-6.9, 15.3), (-6.9, 13.7), (-24, 13.7), (-24, 16.2)])
    # The palace's south front: the deep flat roof on its row of columns.
    mark = ['###########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': [o1, a.ring(ring), o3], 'p': p, 'v': 15, 'g': mark}
