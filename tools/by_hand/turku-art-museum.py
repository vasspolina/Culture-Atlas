"""Turku Art Museum, Aurakatu 26, on Puolalanmäki hill at the head of Aurakatu.

A granite building with a taller middle block facing the street, a steep glazed roof over it between two pointed turrets,
lower wings to both sides, and behind them a range that runs right across with stone gables at its ends and a small round
turret beside each gable. A glazed stair stands at the back.

Sources: OpenStreetMap way 26491362 and its parts for the plan; Flickr photographs of the front from Aurakatu and of the
side from the west; Esri satellite imagery. No height is published. They are scaled from the front photograph by
the mapped width of the middle block (20.4 m) and checked on the side view, good to about 1 m. The back was seen only from
above: the glazed stair's height is a guess from the three levels OpenStreetMap gives it. The depth of the front terrace
is estimated.

`along` runs north-east along the front, `out` runs south-east, from the hill to Aurakatu.
"""


def draw(h):
    s = h.site(54.8, 60.4542, 22.2617)
    part, box = h.part, s.box
    p = []
    # The terrace and its steps before the entrance.
    p.append(part(box(-13.6, 8.4, 28.8, 33.0), 0, 1.6))
    p.append(part(box(-6.0, 0.8, 33.0, 35.5), 0, 0.8))
    # The body, and the two front wings with their low glazed roofs.
    p.append(part(box(-20.7, 15.4, 4.7, 20.0), 0, 9.6))
    for a0, a1 in ((-20.7, -12.8), (7.6, 15.4)):
        p.append(part(box(a0, a1, 20.0, 25.8), 0, 10.4))
        p.append(part(box(a0 + 1, a1 - 1, 20.6, 24.8), 10.4, 11.7, 1.3, 'hipped'))
    # The range across, gabled at both ends.
    p.append(part(box(-20.7, 15.4, 10.2, 20.0), 9.6, 14.2, 4.6, 'gabled'))
    # The small round turrets behind the gables.
    for a in (-19.9, 14.6):
        p.append(part(s.circle(a, 9.8, 2.4, 16), 0, 10.6))
        p.append(part(s.circle(a, 9.8, 1.7, 16), 10.6, 13.4, 1.3, 'dome'))
    # The middle block, its cornice and its steep glazed roof with a flat ridge.
    p.append(part(box(-12.8, 7.6, 19.0, 28.8), 0, 13.2))
    p.append(part(box(-13.1, 7.9, 19.0, 29.1), 13.2, 13.7))
    p.append(part(box(-11.0, 5.8, 15.5, 27.8), 13.7, 18.8, 5.1, 'mansard'))
    # The front turrets.
    for a in (-11.6, 6.4):
        p.append(part(box(a - 1.2, a + 1.2, 26.7, 29.1), 13.7, 15.4))
        p.append(part(s.circle(a, 27.9, 0.95, 8), 15.4, 20.2, 3.4, 'cone'))
    # The glazed stair at the back and its link.
    p.append(part(box(-11.6, 6.5, -3.9, 0.0), 0, 9.0))
    p.append(part(box(-3.8, -1.5, 0.0, 4.7), 3.0, 7.5))
    # A long glazed roof light on the back part.
    p.append(part(box(-13.5, 5.5, 5.6, 9.2), 9.6, 11.0, 1.4, 'gabled'))
    outline = [(16.0, 4.7), (17.0, 9.6), (15.4, 12.1), (15.4, 25.8), (7.6, 25.8), (7.6, 28.8), (-12.8, 28.8), (-12.8, 25.8),
               (-20.7, 25.8), (-20.7, 12.0), (-22.3, 9.8), (-21.3, 7.9), (-21.3, 4.7), (-3.8, 4.7), (-3.8, 0.0), (-11.6, 0.0),
               (-11.6, -3.9), (6.5, -3.9), (6.5, 0.0), (-1.5, 0.0), (-1.5, 4.7)]
    mark = ['..#.....#..',
            '..#.....#..',
            '..#.###.#..',
            '..#######..',
            '..#######..',
            '..#######..',
            '###########',
            '####.#.####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Up Aurakatu, a little from the left.
    return {'o': [s.ring(outline)], 'p': p, 'v': 338, 'g': mark}
