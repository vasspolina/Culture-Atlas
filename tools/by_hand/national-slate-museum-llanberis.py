"""National Slate Museum (Welsh Slate Museum), Gilfach Ddu, Llanberis: the Dinorwic quarry's workshops, built in 1870 round
a yard, with the house over the entrance arch, two corner towers, and the water wheel's tall house behind.

Sources: the Welsh Government's 1 m lidar surface model; Cadw's list description, no. 22656 (date, plan, use of each range);
OpenStreetMap's outline; photographs on British Listed Buildings (the entrance front, the front from the yard, the smithy
chimneys, and two views from the hill above, which show the whole of it); Esri's aerial view.
Measured: the plan and all main heights, from the lidar, counted from the yard (the road on the east side lies about 2 m
higher). Entrance block eaves 8.7 m, ridge 11.2 m; towers 8.5 and 12.2 m; east and west ranges 4.7 and 7.1 m; south
range 7.9 and 13.3 m; wheel house 15.3 m, its water tank 16.8 m. Estimated: the tips of the louvres and the cupola, and
the smithy chimneys, too thin for the lidar. A round roof the lidar shows in the yard is left out: it stands in neither
of the hill views. The sheds and railway buildings outside the quadrangle are left out.
`along` runs east along the entrance front (bearing 87.6); `out` runs south from the pin, so the front is at out = -54.
"""


def draw(h):
    s = h.site(87.6)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)
    E, S = 87.6, 177.6                                    # the way a slope falls: to the east, to the south
    F, c = -54.4, -1.2                                    # the front; the middle of the entrance block
    # the entrance block: an archway through it
    box(-12.4, c - 2.4, F, -44, 0, 8.7)
    box(c + 2.4, 10.0, F, -44, 0, 8.7)
    box(c - 2.4, c + 2.4, F, -44, 5.2, 8.7)
    box(c - 2.4, c - 1.7, F, -44, 3.6, 5.2)               # the haunches of the arch
    box(c + 1.7, c + 2.4, F, -44, 3.6, 5.2)
    box(-12.8, 10.4, F - 0.4, -43.6, 8.7, 11.2, 2.5, 'hipped')
    for a in (-10.7, 8.3):
        box(a - 0.7, a + 0.7, -50.6, -47.8, 9.6, 12.8)
    p.append(part(s.circle(c, -49.2, 0.7, 8), 10.8, 13.4))
    p.append(part(s.circle(c, -49.2, 1.0, 8), 13.4, 15.4, 2.0, 'cone'))
    # the corner towers with their octagonal louvres
    for a0, a1 in ((-31.2, -20.4), (19.0, 29.8)):
        m = (a0 + a1) / 2
        box(a0, a1, F, -44.6, 0, 8.5)
        box(a0 - 0.4, a1 + 0.4, F - 0.4, -44.2, 8.5, 12.8, 4.3, 'pyramidal')
        p.append(part(s.circle(m, -49.5, 1.0, 8), 11.6, 14.6))
        p.append(part(s.circle(m, -49.5, 1.3, 8), 14.6, 17.4, 2.8, 'cone'))
    # the high walls between, with what stands behind them
    box(-20.4, -12.4, F, F + 0.7, 0, 7.5)
    box(-20.4, -12.4, F + 0.7, -44.8, 0, 7.2, 2.8, 'skillion', S)
    box(10.0, 19.0, F, F + 0.7, 0, 7.5)
    box(10.6, 19.4, F + 0.7, -27.0, 0, 7.1, 2.5, 'gabled', E)          # the engine shed, running into the yard
    box(6.3, 10.6, -42.4, -37.2, 0, 3.4)
    # the ranges round the yard
    box(19.2, 29.0, -44.6, 26.4, 0, 7.1, 2.5, 'gabled', E)
    box(-30.2, -20.5, -44.6, 27.0, 0, 7.1, 2.4, 'gabled', E)
    box(-38.8, -29.6, -46.0, -39.9, 0, 6.3, 1.7, 'gabled', S)          # twin gables of the fitting shop
    box(-38.8, -29.6, -39.9, -33.8, 0, 6.3, 1.7, 'gabled', S)
    box(-24.0, -8.0, -19.8, -7.4, 0, 7.9, 3.4, 'hipped')               # the cropping shed
    box(-8.2, -2.6, -8.8, -1.8, 0, 3.4, 0.8, 'gabled')
    for o in (-25.6, -13.5, -9.5, -5.4, -1.2, 3.0, 7.4, 11.4, 15.4, 19.4):
        box(-30.9, -29.6, o - 0.6, o + 0.6, 0, 8.6)                    # the smithy chimneys
    box(-35.0, -30.6, 15.0, 27.0, 0, 3.9)
    # the south range, two tall storeys
    box(-34.4, 28.6, 26.0, 40.8, 0, 13.3, 5.4, 'gabled', S)
    box(27.4, 28.8, 31.6, 35.2, 11.0, 15.4)
    box(-34.6, -33.2, 31.6, 35.2, 11.0, 15.0)
    box(-5.0, 7.0, 40.8, 48.0, 0, 5.6, 2.0, 'skillion', S)
    # pattern store, foundry stack, saw shed, and the wheel house with the tank on top
    box(-30.8, -21.3, 40.8, 55.0, 0, 7.2, 2.6, 'gabled', E)
    box(-34.6, -30.8, 40.8, 58.6, 0, 3.7)
    box(-20.0, -16.6, 46.4, 49.8, 0, 12.5)
    box(-30.0, -23.0, 53.6, 59.0, 0, 11.2, 0.9, 'gabled', E)
    box(-18.4, -2.6, 51.6, 59.2, 0, 6.8, 3.8, 'skillion', S + 180)
    box(-32.2, -21.6, 59.0, 65.6, 0, 15.3)
    box(-21.6, -10.4, 59.0, 60.4, 0, 15.3)
    box(-21.6, -10.4, 64.2, 65.6, 0, 15.3)
    box(-11.8, -10.4, 60.4, 64.2, 0, 15.3)
    box(-21.6, -11.8, 60.4, 64.2, 0, 11.0)
    box(-31.8, -19.4, 59.2, 65.4, 15.3, 16.8)
    outer = [(-31.2, F), (29.8, F), (29.4, 40.8), (7.0, 40.8), (7.0, 48.0), (-5.0, 48.0), (-5.0, 40.8), (-21.3, 40.8), (-21.3, 51.6), (-2.6, 51.6), (-2.6, 59.2),
             (-10.4, 59.2), (-10.4, 65.6), (-32.2, 65.6), (-34.6, 58.6), (-34.6, 27.0), (-35.0, 27.0), (-35.0, 15.0), (-30.9, 15.0), (-30.9, -33.8), (-38.8, -33.8), (-38.8, -46.0), (-31.2, -46.0)]
    yard = [(-20.5, -44.4), (10.4, -44.0), (10.6, -27.0), (19.2, -27.0), (19.2, 26.0), (-20.5, 26.0), (-20.5, -7.4), (-8.0, -7.4), (-8.0, -19.8), (-20.5, -19.8)]
    mark = ['.#.......#.',
            '.#...#...#.',
            '###..#..###',
            '###.###.###',
            '###########',
            '###########',
            '#.###.###.#',
            '#.##...##.#',
            '#.##...##.#']
    return {'o': [s.ring(outer), s.ring(yard)], 'p': p, 'v': 178, 'g': mark}
