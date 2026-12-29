"""Leighton House, Holland Park Road, London: Frederic Leighton's red brick house and studio by George Aitchison, built from
1866 on, with the domed Arab Hall of 1877-79 at its west end, the glazed winter studio of 1889 behind, and the Perrin
Galleries by Halsey Ricardo, opened in 1929, to the east (Wikipedia). BDP's round stair and glazed cafe opened in 2022.

Sources: BDP's ground-floor plan (Architecture Today), laid on OpenStreetMap's outline (way 115594423), which has neither the
stair nor the front in the right place; the Environment Agency's 1 m lidar surface; photographs of the street side (Flickr
12677928423, 54038688690), the Arab Hall (15015903182) and the garden side (Jaron James, Dirk Lindner).
Measured by lidar, above the street: house 13.3 m, studio ridge 13.0 m, dome 13.3 m, Perrin Galleries ridge 15 m, low west
block 9.3 m, winter studio about 10.5 m.
Estimated from the photographs: the studio window's gable (14.3 m), the round stair (9.2 m, newer than the lidar), battlements,
finial, chimneys.
`along` runs up Holland Park Road to the east-north-east (bearing 60.5); `out` runs from the house to the street.
"""
import math

A, O = 60.5, 150.5


def draw(h):
    s = h.site(A)
    p = []

    def add(ring, base, top, roof=0, shape='', down=None):
        q = h.part(ring, base, top, roof, shape)
        q[5] = down
        p.append(q)

    # the house on the street: three storeys, deep cornice, hipped roof
    add(s.box(-5.6, 3.1, 1.2, 7.3), 0, 12.0)
    add(s.box(-6.1, 3.6, 0.9, 7.8), 11.6, 12.2)
    add(s.box(-5.6, 3.1, 1.3, 7.3), 12.2, 13.4, 1.2, 'hipped', O)
    add(s.box(-5.6, 3.1, -2.4, 1.2), 0, 11.0)
    add(s.box(0.7, 2.9, 7.3, 7.8), 0, 5.4)                                 # the stone door case
    # the lower west block with its battlements
    add(s.box(-10.6, -5.6, -2.4, 7.2), 0, 9.3)
    add(s.box(-11.9, -10.6, 2.9, 6.7), 0, 9.3)
    for a in (-10.2, -9.1, -8.0, -6.9):
        add(s.box(a - 0.35, a + 0.35, 6.8, 7.2), 9.3, 10.2)
    for o in (3.3, 4.4, 5.5, 6.4):
        add(s.box(-11.9, -11.5, o - 0.3, o + 0.3), 9.3, 10.2)
    # the Arab Hall
    c, d = -14.2, 0.0
    add(s.ring([(-17.4, -2.2), (-16.2, -3.4), (-10.6, -3.4), (-10.6, 3.3), (-16.2, 3.3), (-17.4, 2.1)]), 0, 9.3)
    add(s.box(-18.8, -17.4, -2.0, 1.6), 0, 7.4)
    add(s.box(-15.6, -12.8, -4.5, -3.4), 0, 9.3)
    add(s.box(-15.6, -12.8, 3.3, 4.4), 0, 9.3)
    for a, o in ((-15.5, -4.3), (-14.2, -4.3), (-12.9, -4.3), (-15.5, 4.2), (-14.2, 4.2), (-12.9, 4.2), (-17.2, -1.9), (-17.2, 0.0), (-17.2, 1.8)):
        add(s.box(a - 0.3, a + 0.3, o - 0.2, o + 0.2), 9.3, 10.1)
    ang = [math.radians(22.5 + 45 * i) for i in range(8)]
    add(s.ring([(c + 3.2 * math.cos(t), d + 3.2 * math.sin(t)) for t in ang]), 9.3, 10.3)
    add(s.circle(c, d, 2.9, 24), 10.3, 13.3, 2.7, 'dome')
    add(s.circle(c, d, 0.1, 6), 13.2, 14.3)
    # the studio over the garden, its great north window and its apse
    add(s.box(-10.6, 3.1, -11.2, -2.4), 0, 10.7)
    add(s.box(-10.9, 3.4, -11.6, -11.2), 10.1, 10.8)
    add(s.box(-10.6, 3.1, -11.2, -2.4), 10.7, 13.0, 2.3, 'gabled', O)
    add(s.box(-5.5, -1.6, -12.7, -7.5), 0, 14.3, 1.1, 'gabled', A)
    add(s.ring([(-10.6 - 1.9 * math.sin(math.pi * i / 12), -7.4 - 1.9 * math.cos(math.pi * i / 12)) for i in range(13)]), 0, 9.3)
    # the winter studio on its columns, the cafe set back below it, the round stair
    add(s.box(3.1, 5.9, -11.2, -2.2), 0, 11.2, 1.6, 'round', A)
    add(s.box(5.9, 11.6, -9.6, -2.2), 0, 5.4)
    add(s.box(5.6, 12.0, -12.6, -2.2), 5.4, 7.0)
    add(s.box(5.9, 11.8, -11.4, -2.2), 7.0, 10.9, 1.4, 'hipped')
    for a in (6.2, 11.5):
        add(s.circle(a, -12.2, 0.3, 10), 0, 5.4)
    add(s.box(11.6, 14.6, -7.6, -2.3), 0, 8.4)
    add(s.box(14.4, 17.2, -4.8, -2.3), 0, 9.0)
    add(s.circle(15.5, -6.8, 2.2, 24), 0, 9.2)
    # the Perrin Galleries and the glazed link
    add(s.box(5.3, 15.5, -2.3, 6.5), 0, 11.6)
    add(s.box(5.7, 15.1, -1.9, 5.2), 11.6, 15.0, 3.4, 'gabled', O)
    add(s.box(3.1, 5.3, -2.2, 5.0), 0, 9.6)
    # chimneys
    for a, o, w, top in ((-9.6, -7.0, 0.7, 15.6), (2.4, -2.8, 0.7, 15.0), (4.3, -2.2, 0.6, 14.6), (2.6, 3.6, 0.6, 15.6), (-5.3, 3.4, 0.5, 14.8)):
        add(s.box(a - w, a + w, o - 0.9, o + 0.9), 9.0, top)
    o = [(-5.6, 7.3), (-11.9, 7.2), (-11.9, 3.3), (-12.8, 4.4), (-15.6, 4.4), (-17.4, 2.1), (-18.8, 1.6), (-18.8, -2.0), (-17.4, -2.2), (-15.6, -4.5), (-12.8, -4.5),
         (-10.6, -3.4), (-10.6, -5.5), (-12.5, -7.4), (-10.6, -9.3), (-10.6, -11.2), (-5.5, -11.2), (-5.5, -12.7), (-1.6, -12.7), (-1.6, -11.2), (5.6, -11.2),
         (5.6, -12.6), (12.0, -12.6), (12.0, -7.6), (13.5, -7.6), (15.5, -9.0), (17.6, -7.2), (17.2, -2.3), (15.5, -2.3), (15.5, 6.5), (5.3, 6.5), (5.3, 5.0),
         (3.1, 5.0), (3.1, 7.3)]
    mark = ['..#........',
            '..#...#####',
            '.###..#####',
            '#####.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 0, 'g': mark}
