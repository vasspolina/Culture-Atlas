"""National Mining Museum Scotland, Lady Victoria Colliery, Newtongrange: the colliery of 1895 with its headframe and chimney.

Drawn: the pithead halls (three rows of small parallel gables), the headframe, the winding engine house, the arched building beside
it, the visitor centre in the old power house, the chimney, the picking and washing plant on the south.
Not drawn: the covered footbridge over the yard, the white office block, the workshops north of the chimney and by the road, sheds,
coal bunkers and conveyor remains.
Measured: all plans and levels (Scottish Government 50 cm lidar, phase 5, above the cobbled yard, 102.6 m above sea), which
agrees with the Esri aerial: chimney 37.3 m; headframe 31.5, its platform 23; pithead ridges 14.3, 12.3 and 9.0; engine house 13.2;
arched building 15.4; visitor centre 14.6 and 10.4; washing plant 19.1. OpenStreetMap's outlines are right to about 1 m.
Read off the photographs: how the headframe is built (portal, two beams, two hanging boxes, two wheels, raking legs), the
chimney's taper. A guess: the size of the wheels (4.6 m) and the thickness of the headframe's steel.
Left out: curved gable tops, windows, arches, stairs, roof vents, the glass canopy over the entrance.

`along` runs east along the pithead towards the yard (87.4 degrees), `out` south, in metres.
"""


def draw(h):
    b = 87.4
    s = h.site(b, 55.86215, -3.06775)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        p.append(q)

    def row(valleys, o0, o1, eave, ridge):                               # gables side by side, ridges running `out`
        for v, w in zip(valleys, valleys[1:]):
            box(v, w, o0, o1, 0, ridge, round(ridge - eave, 2), 'gabled', b)

    # The pithead halls, north to south.
    row([-40.6, -32.4, -24.9, -17.2, -9.7, -2.1, 5.5, 13.2], -21.0, 4.1, 12.6, 14.3)
    row([13.2, 20.9, 28.9], -21.0, -2.9, 12.5, 14.3)
    box(28.9, 33.4, -21.0, -2.9, 0, 12.5, 3.0, 'skillion', b)
    row([-40.7, -32.5, -25.0, -17.3, -9.7, -2.0, 5.4, 13.0], 4.1, 29.8, 10.3, 12.3)
    row([-40.7, -32.7], 29.8, 44.6, 7.1, 9.0)
    row([-32.7, -25.0, -17.3, -9.9, -1.9, 5.6, 12.4], 29.8, 62.0, 7.1, 9.0)
    # The screens: two gables above the southern hall, the long roof beside them with its raised boxes.
    row([-10.3, -2.2, 5.9], 43.5, 61.5, 13.1, 15.0)
    box(12.4, 25.5, 9.6, 61.2, 0, 14.8, 5.2, 'gabled', b)
    box(15.4, 22.3, 38.0, 46.2, 9.0, 14.1)
    box(15.4, 22.3, 46.2, 56.8, 9.0, 18.9, 1.3, 'gabled', b)
    # The washing plant.
    box(31.3, 45.3, 33.6, 57.0, 0, 19.1, 2.8, 'gabled', b)
    box(31.4, 45.2, 57.0, 67.4, 0, 14.4, 2.8, 'gabled', b)
    # The arched building, the winding engine house, the link between it and the north side.
    box(13.4, 38.3, -3.9, 12.0, 0, 15.4, 5.2, 'gabled', b + 90)
    box(33.4, 56.1, -21.0, -6.6, 0, 13.2, 3.5, 'gabled', b + 90)
    box(38.3, 42.0, -6.6, -3.0, 0, 10.2)
    box(20.2, 26.1, -30.6, -21.0, 0, 14.8), box(26.1, 29.2, -29.2, -21.0, 0, 12.4)
    box(29.2, 53.5, -29.2, -25.1, 0, 10.3), box(29.2, 53.5, -25.1, -21.0, 0, 6.5)
    # The visitor centre in the old power house.
    box(53.5, 63.6, -44.8, -18.7, 0, 10.4, 3.1, 'gabled', b)
    box(63.6, 68.2, -44.8, -27.5, 0, 10.3), box(63.6, 68.2, -27.5, -18.4, 0, 6.3)
    box(68.2, 83.4, -45.2, -18.2, 0, 14.6, 3.4, 'gabled', b)
    # The chimney.
    for r, z0, z1 in ((2.75, 0, 12), (2.6, 12, 25), (2.45, 25, 37.3)):
        p.append(part(s.circle(46.6, -45.6, r, 28), z0, z1))
    # The headframe: trestle, platform, wheels, the portal and its two beams, the hanging boxes, the raking legs.
    for a in (5.3, 13.2):
        for o in (-16.7, -11.4):
            box(a - .4, a + .4, o - .4, o + .4, 12.4, 22.3)
    box(4.9, 13.6, -16.7, -16.3, 17.2, 17.8), box(4.9, 13.6, -11.8, -11.4, 17.2, 17.8)
    box(4.7, 14.2, -17.0, -11.0, 22.3, 23.1)
    for o in (-15.1, -12.9):
        for d, w in ((-2.0, 1.1), (-1.1, 2.0), (0, 2.3), (1.1, 2.0), (2.0, 1.1)):
            z = 25.4 + d
            box(9.4 - w, 9.4 + w, o - .15, o + .15, round(z - .55, 2), round(z + .55, 2))
    for o in (-15.6, -12.2):
        box(13.8, 14.3, o - .25, o + .25, 12.4, 31.5)
        box(4.0, 13.8, o + (.2 if o < -14 else -.6), o + (.6 if o < -14 else -.2), 29.4, 30.0)
        box(4.0, 5.9, o + (0 if o < -14 else -1.3), o + (1.3 if o < -14 else 0), 25.6, 30.1)
        box(4.7, 5.2, o - .2, o + .2, 23.1, 25.6)
        for k in range(8):
            box(14.0 + k * 1.2, 15.4 + k * 1.2, o - .3, o + .3, round(20.6 - k * 1.0, 1), round(21.9 - k * 1.0, 1))
    box(13.8, 14.3, -15.4, -12.4, 30.3, 31.5)
    ring = [(-40.7, -21.0), (20.2, -21.0), (20.2, -30.6), (26.1, -30.6), (26.1, -29.2), (53.5, -29.2), (53.5, -44.8), (68.2, -44.8),
            (68.2, -45.2), (83.4, -45.2), (83.4, -18.2), (68.2, -18.2), (56.1, -18.7), (56.1, -6.6), (42.0, -6.6), (42.0, -3.0),
            (38.3, -3.0), (38.3, 12.0), (25.5, 12.0), (25.5, 61.2), (12.4, 61.2), (12.4, 62.0), (-32.7, 62.0), (-32.7, 44.6),
            (-40.7, 44.6)]
    mark = ['...###.....',
            '...#.#...#.',
            '.###.#...#.',
            '.#.###...#.',
            '.#####...#.',
            '..#.#....#.',
            '..###.#..#.',
            '.#.#.###.##',
            '####.######',
            '###########',
            '##.#####.##']
    # From the yard: arched building on the left, engine house in the middle, visitor centre and chimney on the right.
    return {'o': [s.ring(ring), s.box(31.3, 45.3, 33.6, 67.4), s.circle(46.6, -45.6, 2.75, 28)], 'p': p, 'v': 292, 'g': mark}
