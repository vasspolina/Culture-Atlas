"""Maidstone Museum, St Faith's Street, Maidstone: Chillington Manor, an early Elizabethan brick house, restored in 1875 and
enlarged since, Grade II* (the listed building entry); east wing by Hugh Broughton Architects.

The old house stands at the back of a court with three gabled bays; a two-storey brick wing runs from it to the street on
each side, each with a pair of gables and a flat, top-lit roof between them. On the corner is the new entrance, a gold
metal box with sawtooth roof lights over a glass ground floor; behind the east gable a lower gold wing climbs the slope
and ends in a glass room. At the back a timber-framed range, a stone one and a timber tower with a tall pyramid roof.

Sources: the architects' section, east elevation and ground plan (ArchDaily and other press), photographs of the street, the court, the
corner and the garden side, an oblique aerial, vertical aerials of three dates (they lean opposite ways and were averaged),
OpenStreetMap's outline. Read off the drawings at their scale bar: the east side (gold boxes 8.1 m, sawteeth 9.2, ridge
11.6, eaves 7.7, all from the pavement at the corner). Estimated from photographs: the old house (bays 11.3 m), the west wing,
given the east wing's heights, and the whole garden side, tower included (15.4 m). No lidar was to be had. The garden lies about
2 m above the street, which the model does not show; the shaped gables are drawn plain. Left out: chimneys, finials.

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
    # the two street wings: gables at the outer edges, a flat roof between, a slope to the street in front of it
    for a0, a1, a2, a3, back in ((-32.3, -25.6, -22.3, -15.6, 5), (.6, 6.7, 13.7, 19.9, 4.3)):
        for x0, x1 in ((a0, a1), (a2, a3)):
            p += [roof(x0, x1, back, 21.4, 7.7, 11.4, 'gabled', A), roof(x0, x1, 21.3, 21.8, 8.2, 12, 'gabled', A)]
        p += [P(b(a1, a2, back, 18.6), 0, 9.8), roof(a1, a2, 18.6, 21.3, 7.5, 9.8, 'skillion', O)]
    p += [
        P(b(-32, -15.6, -2.5, 5), 0, 7),
        # the hall wing and its east gable
        roof(16.8, 28.2, 4.3, 11.7, 7.7, 11.4, 'gabled', O), roof(28.1, 28.6, 4.3, 11.7, 8.2, 12, 'gabled', O),
        # the gold corner box over glass
        P(b(19.9, 27.4, 11.7, 20.8), 0, 3.7), P(b(19.9, 28.6, 12.8, 21.8), 3.7, 8.1), P(b(19.9, 28, 11.7, 12.8), 0, 7.4)]
    for o1 in (21.3, 18.6, 15.9):
        p.append(roof(20.5, 28, o1 - 2.4, o1, 8.2, 9.2, 'skillion', O, 8.1))
    p += [
        # the rear gold wing, its glass room, the store behind and the link
        P(b(22.7, 28.6, -13, -5), 0, 4.5), P(b(22.9, 28.4, -12.8, -5), 4.5, 8.1), P(b(22.7, 28.6, -5, 2.9), 0, 8.1),
        P(b(9.7, 22.7, -10.3, 0), 0, 8), P(b(11.2, 22.4, -8.8, -.3), 8, 9.7), P(b(8.6, 28, 0, 4.3), 0, 7.4),
        # the old house: one range, three bays on the court
        roof(-15.6, 2.4, -2.2, 6.1, 7, 10.3, 'gabled', O)]
    for a in (-13.6, -7.9, -2.1):
        p.append(roof(a - 1.6, a + 1.6, 3.5, 7.4, 9.5, 11.3, 'gabled', A))
    p += [
        # the garden side: link, timber range, cross wing, stone range, tower
        P(b(-3, 5.3, -9.3, -2.2), 0, 6),
        roof(-3.6, 1.2, -29, -4, 5.4, 7.8, 'gabled', A), roof(-1.2, 6.3, -14.5, -9.3, 6.5, 9.5, 'gabled', O),
        roof(-1.2, 9, -29, -23.6, 5.6, 8.2, 'gabled', O),
        P(b(-.1, 4.5, -22.8, -18.2), 0, 11.5), P(b(-.7, 5.1, -23.4, -17.6), 11.5, 15.4, 3.9, 'pyramidal')]
    o = [(-3.6, -29), (9, -29), (9, -23.6), (4.5, -23.6), (4.5, -14.5), (6.3, -14.5), (6.3, -9.3), (5.3, -9.3), (5.3, -2.2), (8.6, -2.2), (9.7, -10.3),
         (22.7, -10.3), (22.7, -13), (28.6, -13), (28.6, 21.8), (.6, 21.8), (.6, 7.4), (-15.6, 7.4), (-15.6, 21.8), (-32.3, 21.8), (-32.3, -2.5), (-3.6, -2.5)]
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
