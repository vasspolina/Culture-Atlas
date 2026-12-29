"""Memo Arts Centre (Barry Memorial Hall), Gladstone Road, Barry: a memorial to the dead of the First World War, facing
the town's cenotaph.

A tall oblong hall of brick and pale stone under one hipped slate roof behind a parapet, with a little wider block at
each end; the front has a projecting stone centre with tall windows and a raised, slightly arched top over the doors,
and a small ventilation turret stands on the ridge. A low wing with sloping roofs round a flat middle lies on the road
side, a plain box on the other.

Measured: plan from OpenStreetMap (way 101108676); every height from the Welsh Government's 1 m lidar surface, which
fits that plan, above the ground beside the building (26.8 m above sea; the site falls about 1.5 m from front door to
road): parapet 15.2 m at the ends and 14.1 m between, ridge 20.1 m, turret 23 m, low wing 5.2 to 6.9 m, west box 8 m.
Estimated from photographs: the raised centre of the front (16.6 m), the turret's shape, the doors and steps.
Seen: the front straight on, the front with the road side, the road side; the west and the back only from the air.

`along` runs along the front from the road, west-north-west (bearing 297); `out` runs north-north-east, towards the
cenotaph; the front is at out = 7.
"""


def draw(h):
    s = h.site(297, 51.4042, -3.275)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The hall between its two end blocks, parapets, and the one hipped roof over all.
    p.append(part(box(2.6, 23.6, -35, -4), 0, 14.1))
    p.append(part(box(1.4, 24.8, -4, 6.2), 0, 15.2))
    p.append(part(box(2, 25.6, -44.9, -35), 0, 15.2))
    roof(box(3.2, 23, -43.8, 5), 14, 20.1, 5.1, 'hipped')
    # The projecting centre of the front with its raised top, the doors' surround and the steps.
    p.append(part(box(7.8, 18.5, 5, 7), 0, 16))
    p.append(part(box(10.2, 16.1, 5.6, 7), 16, 16.6))
    p.append(part(box(9.9, 16.4, 7, 7.4), 0, 5))
    p.append(part(box(8.2, 18.1, 7, 8.8), 0, .4))
    # The turret on the ridge.
    p.append(part(box(11.9, 14.3, -20.4, -18), 19.2, 21.2))
    p.append(part(box(12.3, 13.9, -20, -18.4), 21.2, 22.3))
    roof(box(12.2, 14, -20.1, -18.3), 22.3, 23, .7, 'pyramidal')
    # The low wing on the road side: flat in the middle, sloping roofs along the road and at both ends.
    p.append(part(s.ring([(-18.2, -29.1), (-18.2, -10.6), (-16.6, -10.6), (-16.6, -4), (-15.7, -2.7), (-10.1, -2.7), (-10.1, -3.8),
                          (2, -3.6), (2, -35.2), (-15.2, -35.8), (-16.2, -29.1)]), 0, 5.2))
    roof(box(-18, -13.4, -28.9, -10.6), 4.6, 6.9, 2.3, 'skillion', 117)
    roof(box(-16.4, -5.4, -21, -4.2), 5.2, 6.9, 1.7, 'hipped')
    roof(box(-15.4, -5, -35.4, -28.9), 5.2, 6.9, 1.7, 'hipped')
    # The plain box on the west.
    p.append(part(box(25.4, 36, -43.6, -26.8), 0, 8))

    outline = s.ring([(36, -43.6), (36, -26.8), (24, -26.8), (23.6, -4), (24.8, -4), (24.8, 6.2), (18.5, 6.2), (18.5, 7), (7.8, 7),
                      (7.8, 6.2), (1.4, 6.2), (1.4, -3.6), (-10.1, -3.8), (-10.1, -2.7), (-15.7, -2.7), (-16.6, -4), (-16.6, -10.6),
                      (-18.2, -10.6), (-18.2, -29.1), (-16.2, -29.1), (-15.2, -35.8), (2, -35.2), (2, -44.9), (25.6, -44.9), (25.6, -43.6)])
    # The front: the raised stone centre with its tall windows over the doors, plainer brick bays on either side.
    mark = ['....###....',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '####...####',
            '#.##...##.#',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 220, 'g': mark}
