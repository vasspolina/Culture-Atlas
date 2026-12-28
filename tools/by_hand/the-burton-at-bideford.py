"""The Burton at Bideford (Burton Art Gallery and Museum), Kingsley Road, on the edge of Victoria Park.

A long, low, white building of one storey under one big slate roof: a broad plain gable with a chimney-like top on the
entrance side (south), a hip at the park end, and low lean-to rooms along both sides under the same roof, which flattens
over them; a small raised roof stands on the ridge near the entrance.

Measured: the plan from OpenStreetMap (way 169586912); the roofs from the Environment Agency's 1 m lidar surface, above
the forecourt (4.8 m above sea): ridge 8.4 m, the bend in the slope 4.2 m, outer eaves about 3 m, raised roof 9.4 m.
Estimated, scaled from the straight-on photograph of the gable (14.3 m wide): the gable's chimney-like top (10.9 m) and
the kneelers (4.1 m). The recesses of the east side are placed from photographs, not measured.
Seen: the south gable straight on, the south with the east side, the east side from the park; the north and west only
from the air.

`along` runs east (bearing 90), `out` runs south, towards the entrance; the gable is at out = 25.1.
"""


def draw(h):
    s = h.site(90, 51.0213, -4.2051)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The big roof: gabled to the south, hipped to the park.
    roof(box(-10.2, 4.1, -13.6, 6), 0, 8.4, 4.4, 'hipped')
    roof(box(-10.2, 4.1, -5, 24.7), 0, 8.4, 4.4, 'gabled')
    # The gable wall stands just clear of the slates, with the chimney-like top on it.
    m = -3.05
    roof(box(m - 7.2, m + 7.2, 24.6, 25.1), 0, 8.6, 4.4, 'gabled', None, 1)
    p.append(part(box(m - .8, m + .8, 24.3, 25.2), 7.6, 9.5))
    p.append(part(box(m - .5, m + .5, 24.3, 25.2), 9.5, 10.9))
    # The raised roof on the ridge.
    roof(box(m - 1.7, m + 1.7, 14.9, 19.8), 7.2, 9.4, .9, 'gabled')
    # The lean-to rooms: west side, park end, and the east side with its glazed recesses between white bays.
    roof(box(-12.8, -10.2, -15, 18.2), 0, 4.1, 1.2, 'skillion', 270)
    roof(s.ring([(-12.8, -17.7), (7, -17.7), (4.1, -13.6), (-10.2, -13.6)]), 0, 4.2, 1.2, 'skillion', 0)
    p.append(part(box(-12.8, -10.2, -17.7, -13.6), 0, 2.9))
    p.append(part(box(4.1, 7, -17.7, -13.6), 0, 2.9))
    roof(box(4.1, 7, -15, 17.9), 2.2, 4, 1, 'skillion', 90)
    p.append(part(box(4.1, 5.6, -15, 17.9), 0, 2.2))
    for o0, o1 in ((-15, -10), (-7.4, -2.4), (.2, 5.2), (7.8, 17.9)):
        p.append(part(box(5.6, 7, o0, o1), 0, 2.2))

    outline = s.ring([(-12.8, -17.7), (7, -17.7), (7, 17.9), (4.1, 17.9), (4.1, 25.1), (-10.2, 25.1), (-10.2, 18.2), (-12.8, 18.2)])
    # The broad white gable, its chimney-like top, the three small windows and the door.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..##.#.##..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 345, 'g': mark}
