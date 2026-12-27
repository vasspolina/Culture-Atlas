"""Amdavad ni Gufa, Ahmedabad (Balkrishna Doshi with M. F. Husain, 1995).

An underground gallery that shows as a cluster of white mosaic domes on a paved mound: two large domes with a wide
chimney each, a long dome with two horns, and some fifteen small ones, with an arched
mouth in a round brick wall at each end.

The architect's plan and two sections (published by ArchEyes) give the circles; the plan was scaled and turned onto Esri's
satellite picture by the two stairs, the two outlying domes and the horned dome, which agree within about a
metre (0.0587 m to a pixel, so the large domes are about 7 m across). OpenStreetMap's outline lies about 3 m further
north. Heights come from the sections at that scale: mound 1.1 m, chimneys about 5.4 and 6.2 m; those of the small domes are
estimated from photographs (five seen, from the west stair and the side). The ribs, portholes and black snake are left out.
`along` runs with the plan's left-to-right (bearing 245), `out` with its downward side.
"""


def draw(h):
    s = h.site(245, 23.03624, 72.5497)
    part = h.part
    k = 0.0587
    # The plan's pixel (185, 505), the outlying dome, stands 13.0 m east and 7.5 m north of the site's point.
    a0, o0 = s.of([72.5497 + 13.0 / s.k, 23.03624 + 7.5 / 111320])

    def at(x, y):
        return a0 + (x - 185) * k, o0 + (y - 505) * k

    def ring(pts):
        return s.ring([at(*q) for q in pts])

    mound = [(100, 350), (150, 400), (215, 415), (262, 375), (318, 345), (322, 268), (390, 258), (480, 262), (570, 285), (650, 325), (735, 395),
             (792, 460), (795, 480), (750, 500), (700, 560), (665, 640), (590, 662), (480, 668), (350, 660), (215, 632), (150, 550), (115, 450)]
    inner = [(140, 470), (250, 430), (330, 360), (400, 330), (500, 330), (620, 372), (730, 460), (740, 520), (660, 570), (560, 590),
             (420, 610), (300, 620), (190, 610), (150, 560)]
    p = [part(ring(mound), 0, 0.5), part(ring(inner), 0.5, 1.0)]

    def dome(x, y, r, top):
        a, o = at(x, y)
        p.append(part(s.circle(a, o, r * k + 0.25, 24), 0.5, top, top - 1.0, 'dome'))
        return a, o

    for x, y, r, top, chimney in ((387, 487, 60, 3.8, 5.4), (580, 483, 66, 4.3, 6.2)):
        a, o = dome(x, y, r, top)
        cx, cy = at(x - 11 if x < 400 else x + 3, y + 7)
        p.append(part(s.circle(cx, cy, 1.15, 16), top - 0.6, top + 0.2))
        p.append(part(s.circle(cx, cy, 0.8, 16), top + 0.2, chimney))
    # The long dome with its two horns.
    import math
    a, o = at(467, 412)
    p.append(part(s.ring([(a + 3.7 * math.cos(math.pi * i / 14), o + 2.4 * math.sin(math.pi * i / 14)) for i in range(28)]), 0.5, 3.2, 2.2, 'dome'))
    for x in (442, 492):
        a, o = at(x, 414)
        p.append(part(s.circle(a, o, 0.7, 12), 2.2, 4.3, 1.6, 'cone'))
    for x, y, r in ((333, 424, 24), (378, 403, 24), (305, 467, 25), (265, 520, 31), (312, 565, 32), (390, 567, 20), (460, 538, 28),
                    (514, 530, 19), (489, 482, 24), (317, 512, 17), (360, 555, 12), (421, 551, 11), (671, 492, 27), (185, 505, 28), (208, 567, 22)):
        dome(x, y, r, round(1.3 + r * k * 0.95, 2))
    # The east stair: a dome over a round brick wall, with steps before it; then the west one, with the arched mouth.
    dome(290, 388, 29, 3.2)
    a, o = at(290, 388)
    p.append(part(s.arc(a, o, 2.3, 2.7, 150, 262), 0, 1.5))
    p.append(part(s.arc(a, o, 2.3, 2.7, 292, 345), 0, 1.5))
    for i in range(3):
        p.append(part(s.arc(a, o, 2.7, 3.9 - i * 0.4, 195, 262), i * 0.17, (i + 1) * 0.17))
    dome(720, 530, 30, 2.9)
    a, o = at(720, 530)
    p.append(part(s.arc(a, o, 2.3, 2.7, 22, 125), 0, 1.4))
    p.append(part(s.arc(a, o, 2.3, 2.7, -55, -5), 0, 1.4))
    for i in range(3):
        p.append(part(s.arc(a, o, 2.7, 3.9 - i * 0.4, 22, 100), i * 0.17, (i + 1) * 0.17))
    mark = ['.......##..',
            '..#....##..',
            '..#...####.',
            '.###.######',
            '#####.#####',
            '###########',
            '#.##.##.###',
            '###########']
    return {'o': [ring(mound)], 'p': p, 'v': 76, 'g': mark}
