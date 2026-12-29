"""Gl. Holtegaard, Holte: the baroque country house Lauritz de Thurah built for himself in 1755-57, an exhibition house since the
conversion of 1979-83 by Joergen Ott; the triangular gable over the forecourt door was added by Vilhelm Holck in the early 1900s
(lex.dk, Wikipedia). One storey under tall hipped roofs of black tiles: a long middle with a bell turret, a lower pavilion at each end.

Seen in photographs: the garden front near (glholtegaard.dk) and far, the forecourt front and the gate (lex.dk).
Measured: the plan, OpenStreetMap's outline, checked on Esri's aerial. Estimated: where the middle ends and all heights, scaled on the far,
square view of the garden front by its mapped length (eaves 4.3 m, ridge 9.0, turret 12.7; pavilions 3.9 and 7.0).
Left out: chimneys, the turret's weathervane, garden walls and statues; the thatched gate range, the cafe pavilion and the
building by the road, which stand apart round the forecourt.

`along` runs south with the fronts (bearing 167.3); `out` runs west, from the garden to the forecourt.
"""


def draw(h):
    B = 167.3
    s = h.site(B, 55.8289, 12.5175)
    b, part = s.box, h.part
    c, o0, o1 = -2.15, -5.75, 4.4
    m = (o0 + o1) / 2
    EAVE, RIDGE = 4.3, 9.0
    p = [part(b(c - 14.05, c + 14.05, o0, o1), 0, RIDGE, RIDGE - EAVE, 'hipped')]
    # The end pavilions, their roofs tied to the middle by a short ridge.
    for d in (-1, 1):
        x0, x1 = sorted((c + d * 14.05, c + d * 21.55))
        k0, k1 = sorted((c + d * 11.6, c + d * 17.6))
        p += [part(b(x0, x1, o0 + .3, o1 - .3), 0, 7.0, 3.1, 'pyramidal'), part(b(k0, k1, m - 3.4, m + 3.4), 3.9, 6.2, 2.3, 'gabled')]
        p[-1][5] = (B + 90) % 360
    # The garden side: the stone middle with its balustrade, the steps.
    p += [part(b(c - 3.9, c + 3.9, o0 - .3, o0 + .5), 0, 5.6)]
    p += [part(b(c - 2.6 - i * .35, c + 2.6 + i * .35, o0 - .65 - i * .35, o0 - .3 - i * .35), 0, .6 - i * .2) for i in range(3)]
    # The forecourt side: the gable over the door, its steps.
    p += [part(b(c - 3.9, c + 3.9, o1 - 3, o1 + .3), 0, 7.1, 2.8, 'gabled')]
    p[-1][5] = (B + 0) % 360
    p += [part(b(c - 2.2 - i * .35, c + 2.2 + i * .35, o1 + .3 + i * .35, o1 + .65 + i * .35), 0, .6 - i * .2) for i in range(3)]
    # Dormers: three to the garden, two to the forecourt.
    for a, side in ((-9.1, -1), (0, -1), (9.1, -1), (-8, 1), (8, 1)):
        e = o0 if side < 0 else o1
        y0, y1 = sorted((e - side * 1.2, e - side * 3.4))
        p += [part(b(c + a - .75, c + a + .75, y0, y1), 5.2, 7.5, .6, 'gabled')]
        p[-1][5] = B
    # The bell turret: clock storey, open arches on four corners, dome.
    p += [part(b(c - .95, c + .95, m - .95, m + .95), 8.3, 9.7)]
    p += [part(b(c + x - .22, c + x + .22, m + y - .22, m + y + .22), 9.7, 11.0) for x in (-.7, .7) for y in (-.7, .7)]
    p += [part(b(c - .92, c + .92, m - .92, m + .92), 11.0, 11.4), part(s.circle(c, m, .95, 16), 11.4, 12.7, 1.3, 'dome')]
    o = [b(c - 21.55, c + 21.55, o0, o1)]
    mark = ['.....#.....',
            '....#.#....',
            '....###....',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the garden, a little to the south.
    return {'o': o, 'p': p, 'v': 280, 'g': mark}
