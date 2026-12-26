"""Museo Emilio Caraffa, Av. Poeta Lugones 411, Cordoba (Argentina): the curved classical museum on its mound by the square, joined
in 2007-2008 by glass bridges (GGMPU Arquitectos and Lucio Morini) to the former physical-education institute behind it
(refitted by MZARCH).

Everything is laid out on the architects' roof plan published by ArchDaily, fitted to OpenStreetMap's outline of the
building (to about 2 m; an aerial photograph agrees once it is moved 3 m to match the mapped streets). Heights are read
off the general sections published with it, scaled by the 35 m glass bridge, and checked on the photographs there: the
aerial view from the north-west, the front from the square, the bridges from both sides. Zero is the foot of the
classical front. The ground rises 1.6 m behind it and falls about 4 m at the glass entrance on the north: the model
stands on level ground, so the sunken entrance and its concrete posts are left out. The south-east block's height
(14.6 m) and the glass room on the roof come from one section only.
Plan points are the roof plan's own pixels, 14.65 to the metre: x runs away from the square (bearing 85.3), y to the
south.
"""
import math


def draw(h):
    m = 14.65
    s = h.site(85.3, -31.42846 + 37.7 / 111320, -64.1835 - 40.35 / (111320 * math.cos(math.radians(31.42846))))

    def q(*pts):
        return s.ring([(x / m, y / m) for x, y in pts])

    def b(x0, x1, y0, y1):
        return q((x0, y0), (x1, y0), (x1, y1), (x0, y1))

    part = h.part
    # The classical museum: its front is a hollow curve of 24 m radius round a centre out in the square.
    cx, cy, r = -263, 662, 356

    def w(deg, back=0):
        t = math.radians(deg)
        return cx + (r + back) * math.cos(t), cy + (r + back) * math.sin(t)

    rear = [(172, 920), (255, 745), (252, 580), (178, 405)]
    front = [w(-33.7 + i * 67.4 / 12) for i in range(13)]
    body = q(*(front + rear))
    recess = q(*([w(-33.7), w(-27)] + [w(-27 + i * 54 / 10, 18) for i in range(11)] + [w(27), w(33.7)] + rear))
    p = [part(body, 0, 3.4), part(recess, 3.4, 10.4), part(body, 10.4, 12.5)]
    for i in range(10):
        x, y = w(-24.3 + i * 5.4, 8)
        p.append(part(s.circle(x / m, y / m, 0.5, 8), 3.4, 10.4))
    # Its three glazed roofs and the double stair at the door.
    p.append(part(q((83, 485), (158, 448), (216, 583), (140, 615)), 12.5, 13.5, 1.0, 'hipped'))
    p.append(part(b(145, 232, 619, 707), 12.5, 13.5, 1.0, 'pyramidal'))
    p.append(part(q((140, 709), (216, 741), (158, 876), (83, 839)), 12.5, 13.5, 1.0, 'hipped'))
    p.append(part(q((28, 560), (64, 548), (92, 662), (64, 778), (28, 765), (42, 662)), 0, 2.2))
    # The gallery behind it and the link.
    p.append(part(b(319, 608, 530, 797), 0, 8.4))
    p.append(part(b(250, 319, 605, 728), 0, 7.0))
    # The glass roof that falls from the first bridge to the entrance stair.
    p.append([[q((178, 405), (283, 405), (283, 600), (258, 600), (252, 580))], 0, 6.6, 3.6, 'skillion', 265, 0])
    # The first glass bridge, north to south, standing out over the entrance; the second over it, west to east.
    p.append(part(b(283, 405, 217, 500), 3.4, 6.9))
    p.append(part(b(283, 319, 500, 605), 3.4, 6.9))
    p.append(part(b(322, 400, 365, 495), 0, 3.4))
    p.append(part(b(330, 396, 370, 488), 6.9, 8.2))
    p.append(part(b(318, 405, 362, 497), 8.2, 11.5))
    p.append(part(b(405, 760, 362, 455), 8.2, 11.5))
    p.append(part(b(340, 383, 413, 450), 11.5, 12.5))
    p.append(part(b(760, 833, 362, 455), 0, 11.5))
    p.append(part(q((833, 407), (905, 376), (922, 400), (833, 444)), 4.7, 8.2))
    # The former institute: two blocks, the stair tower with its iron ornament, the glass rooms on the roof.
    p.append(part(q((965, 282), (1127, 108), (1280, 250), (1137, 400), (1067, 375)), 0, 10.7))
    p.append(part(q((888, 360), (960, 282), (1067, 375), (993, 457)), 0, 14.6))
    p.append(part(q((893, 455), (933, 407), (982, 452), (940, 495)), 0, 19.1))
    p.append(part(q((1078, 348), (1135, 398), (948, 600), (903, 557)), 0, 14.6))
    p.append(part(q((1115, 420), (1288, 582), (1172, 708), (1020, 567), (985, 560)), 0, 14.6))
    p.append(part(q((1060, 385), (1100, 425), (948, 594), (908, 555)), 14.6, 17.0))
    p.append(part(q((1108, 374), (1135, 398), (1112, 422), (1085, 398)), 14.6, 19.1))
    # The way into it and the long gallery on its slanting posts.
    p.append(part(q((870, 580), (945, 645), (925, 668), (985, 750), (905, 690), (845, 600)), 0, 8.0))
    p.append(part(q((925, 668), (1010, 575), (1055, 625), (1047, 680), (985, 750)), 0, 9.9))
    p.append(part(q((985, 750), (1047, 680), (1555, 1143), (1490, 1213), (1428, 1158), (1410, 1178), (1130, 930), (1050, 850)), 5.1, 9.9))
    for f in (0.2, 0.42, 0.64, 0.86):
        for u in (0.15, 0.8):
            x, y = 1047 + 508 * f - 65 * u, 680 + 463 * f + 70 * u
            p.append(part(s.circle(x / m, y / m, 0.5, 8), 0, 5.1))
    outline = [body, b(250, 608, 530, 797), b(283, 833, 217, 500),
               q((833, 407), (888, 360), (1127, 108), (1280, 250), (1125, 420), (1288, 582), (1172, 708), (1055, 625),
                 (1047, 680), (1555, 1143), (1490, 1213), (1130, 930), (845, 600), (900, 500))]
    # The columned front with the glass boxes stepping out to its left.
    mark = ['....#######',
            '....#######',
            '####.......',
            '#..##.#.#.#',
            '#..##.#.#.#',
            '#####.#.#.#',
            '....#.#.#.#',
            '....#######',
            '....#######']
    return {'o': outline, 'p': p, 'v': 120, 'g': mark}
