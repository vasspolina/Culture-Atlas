"""Maidstone Museum, St Faith's Street, Maidstone: Chillington Manor, an early Elizabethan brick house, restored in 1875 and
enlarged since, Grade II* (the listed building entry); east wing by Hugh Broughton Architects.

The old house stands at the back of a court with three gabled bays; a two-storey brick wing runs from it to the street on
each side, each with a pair of gables and a flat, top-lit roof between them. On the corner is the new entrance, a gold
metal box with sawtooth roof lights over a glass ground floor; behind the east gable a lower gold wing climbs the slope
and ends in a glass room. At the back a timber-framed range, a stone one and a timber tower with a tall pyramid roof.

Sources: the architects' section, east elevation and ground plan (ArchDaily and other press), photographs of the street, the court, the
corner and the garden side, an oblique aerial, vertical aerials of three dates, OpenStreetMap's outline (about 2 m too narrow on the
west and too short at the back). Measured on the Environment Agency's open 1 m lidar, plan and roofs, all above the pavement at the corner
entrance (15 m above sea): east wing ridges 10.9 and 11.3 m, west wing 10.8 and 10.4, old house 10.1 with its bays 10.2, range behind
the west wing 9.1, gold boxes 8.1, sawteeth 9.2, store 9.9, garden ranges 7.9 to 9.3. The street falls 3 m to the west wing, the court lies
1.6 m lower and the garden 1 to 2 m higher than the corner; the model stands on level ground.
The lidar shows nothing where the timber tower stands, though photographs before and after 2012 have it: its place and height (16.7 m at the
tip, eaves 12.3) are solved from two photographs together with roofs the lidar gives, good to about half a metre in height, a metre in place.
Estimated: the eaves hidden behind other roofs, the height of the plain gable walls to the street (the shaped gables are drawn plain).
Left out: chimneys, finials.

Frame: h.site(69.6): `along` runs up St Faith's Street (east-north-east), `out` towards it, in metres from the point given.
"""


def draw(h):
    s = h.site(69.6, 51.27607, 0.520556)
    P, b = h.part, s.box

    def roof(a0, a1, o0, o1, eave, top, shape, faces, base=0):
        q = P(b(a0, a1, o0, o1), base, top, round(top - eave, 2), shape)
        q[5] = round(faces % 360, 1)
        return q
    A, O = 69.6, 159.6                                    # bearings of along and out

    p = []
    # the two street wings: gables at the outer edges, a flat roof between, a low cross roof at its street end
    for a0, a1, a2, a3, r1, r2, flat in ((-34.8, -27.6, -24.7, -17.7, 10.8, 10.4, 8.7), (-2.5, 5.5, 11.5, 19.1, 10.9, 11.3, 9.5)):
        for x0, x1, r in ((a0, a1, r1), (a2, a3, r2)):
            p += [roof(x0, x1, 3.6, 21.4, 7.5, r, 'gabled', A), roof(x0, x1, 21.3, 21.8, 7.9, r + .6, 'gabled', A)]
        p += [P(b((a0 + a1) / 2, (a2 + a3) / 2, 3.6, 18), 0, flat), roof(a1 - 1.5, a2 + 1.5, 14.8, 21.3, 7.4, flat + .8, 'gabled', O)]
    p += [
        roof(-32.3, -17.7, -4.5, 3.6, 6.3, 9.1, 'gabled', O),
        # the roof across the back of the east wing, the hall wing and its east gable
        roof(1.5, 15.3, 3.4, 9.4, 7.7, 10.4, 'gabled', O),
        roof(15.3, 28.2, 3.6, 11, 7.8, 11.3, 'gabled', O), roof(28.1, 28.6, 3.6, 11, 8.2, 12, 'gabled', O),
        # the gold corner box over glass
        P(b(19.1, 27.4, 11, 20.8), 0, 3.7), P(b(19.1, 28.6, 12.8, 21.8), 3.7, 8.1), P(b(19.1, 28, 11, 12.8), 0, 7.6)]
    for o1 in (21.3, 18.6, 15.9):
        p.append(roof(20.2, 28, o1 - 2.4, o1, 8.2, 9.2, 'skillion', O, 8.1))
    p += [
        # the rear gold wing, its glass room, the store behind and the link
        P(b(22.7, 28.6, -13.5, -5), 0, 4.5), P(b(22.9, 28.4, -13.3, -5), 4.5, 8.1), P(b(20, 28.6, -5, 3.6), 0, 8.1),
        P(b(7.8, 22.7, -11.3, -1.4), 0, 8.6), P(b(9, 22.2, -9.4, -2), 8.6, 9.9), P(b(7.8, 20, -1.4, 3.6), 0, 7.4),
        # the old house: one range, three bays on the court
        roof(-17.7, 1, -3.3, 4.7, 7, 10.1, 'gabled', O)]
    for a in (-15.6, -10, -4.5):
        p.append(roof(a - 1.6, a + 1.6, 1, 7.8, 8.8, 10.2, 'gabled', A))
    p += [
        # the garden side: timber range, two cross roofs, stone range, tower
        roof(-7.7, -.7, -31, -3, 5.3, 7.9, 'gabled', A), roof(-7.8, 4.8, -8.2, -3.2, 7, 9.3, 'gabled', O), P(b(-.7, 2.5, -10.3, -8.2), 0, 6),
        roof(-8, 5, -15.4, -10.3, 6.3, 8.4, 'gabled', O), roof(-4.2, 7.7, -30.7, -23.3, 6.3, 9, 'gabled', O),
        P(b(-2, 2.4, -23.5, -19.1), 0, 12.3), P(b(-2.3, 2.7, -23.8, -18.8), 12.3, 16.7, 4.4, 'pyramidal')]
    o = [(-7.7, -31), (-.7, -31), (-.7, -30.7), (7.7, -30.7), (7.7, -23.3), (2.7, -23.3), (2.7, -18.8), (-.7, -18.8), (-.7, -15.4), (5, -15.4), (5, -10.3),
         (2.5, -10.3), (2.5, -8.2), (4.8, -8.2), (4.8, -3.2), (1, -3.2), (1, 3.4), (7.8, 3.4), (7.8, -11.3), (22.7, -11.3), (22.7, -13.5), (28.6, -13.5),
         (28.6, 21.8), (-2.5, 21.8), (-2.5, 4.7), (-17.7, 4.7), (-17.7, 21.8), (-34.8, 21.8), (-34.8, 3.6), (-32.3, 3.6), (-32.3, -4.5), (-17.7, -4.5),
         (-17.7, -3.3), (-7.8, -3.3), (-7.7, -8.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 305, 'g': [
        '.#.......#.',
        '###.....###',
        '###.###.###',
        '###########',
        '#.#######.#',
        '#.#######.#',
        '###########',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '###########']}
