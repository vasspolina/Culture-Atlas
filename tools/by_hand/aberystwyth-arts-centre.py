"""Aberystwyth Arts Centre, Penglais Campus: the concrete Great Hall on the university's upper square, the theatre with its
fly tower behind it, and a round building with a two-tier conical roof to the east.

The hall stands above a foyer whose upper floor overhangs a set-back ground floor; a deep box with a sloping underside
leans out over the square, and a second one over the lawn on the other side.

Measured: every roof from the Welsh Government's 1 m lidar surface, above the square (84.9 m above sea); the plan from the
same lidar and OpenStreetMap (way 55215105), which agree. The ground is not level: the lawn to the east lies 4 to 5 m
higher, so the round building and the east side look taller here than they do from the lawn.
Estimated from photographs: the undersides of the two boxes, the set-back of the ground floor, the round roof's rims.
Seen: the square's side from both ends, the lawn side, the round building; the theatre only from the lawn and the air.

`along` runs from the square to the lawn, east-north-east (bearing 70); `out` runs south-south-east along the square.
"""


def draw(h):
    s = h.site(70, 52.4156, -4.06323)
    part, box = h.part, s.box
    p = []
    # The foyer: set-back ground floor on a low terrace, overhanging upper floors.
    p.append(part(box(-4.5, 2.6, -21, 24.5), 0, .6))
    p.append(part(box(2.6, 32.4, -22.2, 22), 0, 4.2))
    p.append(part(box(-.4, 32.4, -22.2, 24.8), 4.2, 13))
    # The Great Hall stepping up through it.
    p.append(part(box(5, 25.2, -9.3, -4.5), 13, 14.9))
    p.append(part(box(3.4, 27.4, -4.5, 21.8), 13, 16.7))
    p.append(part(box(5, 25.2, 21.8, 26.8), 4.2, 14.9))
    # The two boxes leaning out, their undersides sloping back to the wall.
    for a0, a1, z in ((-3.6, -2.5, 10.4), (-2.5, -1.4, 9.7), (-1.4, 3.4, 9)):
        p.append(part(box(a0, a1, -1.6, 19.8), z, 15))
    p.append(part(box(27.4, 33.4, -1.6, 19.8), 9.2, 15))
    p.append(part(box(33.4, 34.6, -1.6, 19.8), 9.8, 15))
    # North of the hall: a low link, the range with a sloping roof, the flat-roofed ranges round the theatre.
    p.append(part(box(0, 17.6, -30, -22.2), 0, 7.2))
    p.append([[box(17.6, 41, -44.5, -22.2)], 0, 13.8, 1.8, 'skillion', 250, 0])
    p.append(part(box(28, 64, -62, -44.5), 0, 11.9))
    p.append(part(box(30.5, 40.6, -59.2, -51), 11.9, 13.1))
    p.append(part(box(41, 64, -44.5, -20.4), 0, 12))
    p.append(part(box(32.4, 64, -22.2, -12.4), 0, 11.8))
    # The theatre and its fly tower.
    p.append(part(box(42, 62, -42, -20.6), 11.8, 16.1))
    p.append(part(box(43, 59.6, -52, -42), 11.8, 23.7))
    # The curved link to the round building.
    link = [(32.4, -12.4), (44, -13.8), (52, -17), (55, -10), (51.7, -9.3), (44.2, -6.5), (36.9, -4.3), (32.4, -3.8)]
    p.append([[s.ring(link)], 0, 12.7, 2.2, 'skillion', 160, 0])
    # The round building: a wide lower cone, a glazed drum, a second cone.
    a, o = 59.2, -6.6
    p.append(part(s.circle(a, o, 11.3), 0, 6.8))
    p.append([[s.circle(a, o, 12.8)], 6.6, 12.4, 5.5, 'cone', None, 0])
    p.append(part(s.circle(a, o, 6.4), 6.8, 12.6))
    p.append([[s.circle(a, o, 7.2)], 12.3, 15.4, 2.9, 'cone', None, 0])

    east = [(a + dx, o + dy) for dx, dy in ((8.5, -9.5), (11.5, -5.6), (12.8, 0), (11.5, 5.6), (8.5, 9.5), (4, 12.2), (0, 12.8), (-4, 12.2), (-8.5, 9.5), (-11.2, 6.2))]
    outline = s.ring([(-4.5, -21), (0, -21), (0, -30), (17.6, -30), (17.6, -44.5), (28, -44.5), (28, -62), (64, -62), (64, -18)] + east +
                     [(51.7, -9.3), (44.2, -6.5), (36.9, -4.3), (32.4, -3.8), (32.4, -1.6), (34.6, -1.6), (34.6, 19.8), (32.4, 19.8),
                      (32.4, 24.8), (25.2, 24.8), (25.2, 26.8), (5, 26.8), (5, 24.8), (-4.5, 24.8)])
    # The side on the square: the hall over the leaning box, the band of glass, the open ground floor.
    mark = ['...######..',
            '...######..',
            '###########',
            '#..########',
            '#..########',
            '#...######.',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '..#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
