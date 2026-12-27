"""National Museum, Bloemfontein: the main museum building on Aliwal Street, between Charles and Henry Streets
(opened January 1915).

A tall single block of plastered walls over a rough stone base, under red tile roofs: two wings come forward to the
street with a planted forecourt between them, and in the middle of the recessed front four Ionic columns stand in an
opening in the wall, before the door. Pitched ranges run round all four sides, two wide halls lie inside them, and a
small court is left in the middle.

Measured: the plan from OpenStreetMap (way 331013093), checked against Esri World Imagery, from which the roof lines,
halls and court are taken. Estimated: the heights, scaled from people at the door in photographs of the Aliwal Street
front: eaves 8 m, ridges about 10.3 m, the stone base 3.2 m. The inner roofs are seen only from above, so their heights
are a guess. The low block at the back (4 m) is seen only from above. The buildings east of it are left out.
Seen: the west front (three photographs) and from above.

`along` runs north up Aliwal Street (bearing 13), `out` runs east, away from it; the wings' fronts are at out = -23.
"""


def draw(h):
    s = h.site(13, -29.1151, 26.2191)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    north, east, south, west = 13, 103, 193, 283
    # The two wings toward the street, on their stone base, and the long ranges behind them.
    for a0, a1 in ((-19.6, -5.6), (17.9, 32.1)):
        p.append(part(box(a0 - .2, a1 + .2, -23.3, -13.4), 0, 3.2))
        p.append(part(box(a0, a1, -23, -13.4), 0, 8))
        roof(box(a0 - .7, a1 + .7, -23.7, -9), 8, 10.5, 2.5, 'hipped')
    for a0, a1 in ((-19.6, -12.6), (25.1, 32.1)):
        p.append(part(box(a0, a1, -13.4, 18), 0, 8))
        roof(box(a0 - .6, a1 + .6, -16, 18.6), 8, 10.2, 2.2, 'hipped')
    p.append(part(box(-12.6, 25.1, 11.5, 18), 0, 8))
    roof(box(-19, 31.5, 11.2, 18.6), 8, 10.2, 2.2, 'hipped')
    # The recessed front: wall on either side, an opening between with the columns, the door wall behind them.
    p.append(part(box(-5.6, 2.4, -13.6, -6.5), 0, 8))
    p.append(part(box(9.9, 17.9, -13.6, -6.5), 0, 8))
    p.append(part(box(2.4, 9.9, -10.8, -6.5), 0, 8))
    p.append(part(box(2.4, 9.9, -13.6, -10.8), 6.6, 8))
    p.append(part(box(2.4, 9.9, -14.6, -10.8), 0, .5))
    for a in (3.4, 4.6, 7.7, 8.9):
        p.append(part(s.circle(a, -13, .42, 12), .5, 6.6))
    roof(box(-8, 20.3, -14.3, -6.2), 8, 10.2, 2.2, 'gabled')
    # The two halls inside, and the roofs that fall toward the small court.
    p.append(part(box(13.7, 25.1, -6.5, 11.5), 0, 7.4))
    roof(box(13.7, 25.1, -6.5, 11.5), 7.4, 9.4, 2, 'skillion', south)
    p.append(part(box(-12.6, -4.2, -6.5, 11.5), 0, 7.4))
    roof(box(-12.6, -4.2, -6.5, 11.5), 7.4, 9, 1.6, 'skillion', south)
    roof(box(8.5, 13.7, -6.5, 11.5), 0, 7.4, 1.6, 'skillion', south)
    roof(box(-4.2, -.5, -6.5, 11.5), 0, 7.4, 1.6, 'skillion', north)
    roof(box(-.5, 8.5, -6.5, 4.6), 0, 7, 1.4, 'skillion', south)
    # The low block at the back.
    p.append(part(box(-1, 10.6, 18, 21.7), 0, 4))

    outline = s.ring([(32.1, -23), (32.1, 18), (10.6, 18), (10.6, 21.7), (-1, 21.7), (-1, 18), (-19.6, 18), (-19.6, -23),
                      (-5.6, -23), (-5.6, -13.6), (17.9, -13.6), (17.9, -23)])
    # A wing at either end, the columns between them.
    mark = ['.##.....##.',
            '####...####',
            '###########',
            '###########',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '###########']
    return {'o': [outline], 'p': p, 'v': 103, 'g': mark}
