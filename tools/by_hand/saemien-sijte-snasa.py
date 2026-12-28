"""Saemien Sijte, the South Sami museum and cultural centre at Snasa (new building, opened 2022): low timber wings turned out from a higher flat-roofed
hall, two of them with one steeply leaning side, and a curved screen of upright logs round the end of the south-east wing.

Plan and heights: Norway's national 1 m lidar (surface less 51.0 m above sea, the ground at the entrance), checked against drone and ground photographs.
Measured: hall 6.1 m; flat roofs north and east of it 4.3; west wing 4.5, its leaning part 7.0 at the top; north-east wing 5.6 at the ridge falling
to 3.7; south-east wing 5.8 at the ridge, 3.5 and 4.2 at the eaves; storage building 1.8 to 2.8. OpenStreetMap's outline (way 1355025285) has the same
shape but its hall lies about 1.8 m too far north, so the walls follow the lidar.
Estimated: the foot of the leaning walls (about a metre out), the height of the log screen (5 m, from photographs: the lidar mostly passes between the
logs), the porch posts.

`along` runs with the hall's long side (bearing 72.4), `out` to its right, towards the south-east, from the point given; the two wings are laid out in a
second frame at the same point, bearing 44.3.
"""


def draw(h):
    n, y = h.site(72.4, 64.2624, 12.3407), h.site(44.3, 64.2624, 12.3407)

    def lean(ring, base, top, roof, down):        # one-way roof, falling towards the bearing `down`
        q = h.part(ring, base, top, roof, 'skillion')
        q[5] = round(down % 360, 1)
        return q

    N = lambda a, o: n.at(a, o)
    Y = lambda a, o: y.at(a, o)

    def mix(*pts):
        return list(pts) + [pts[0]]

    p = [
        # the hall, its south-east corner cut off along the wings
        h.part(n.ring([(19.8, -65.2), (52.7, -65.2), (52.7, -52.4), (46, -48.8), (19.8, -48.8)]), 0, 6.1),
        h.part(n.box(20.8, 57, -71.4, -65.2), 0, 4.3),                                            # rooms along the north
        h.part(mix(N(52.7, -65.2), N(57, -65.2), N(57, -61), Y(79, -27.5), Y(79, -21), Y(71, -21), N(52.7, -52.4)), 0, 4.2),
        # west wing and its leaning part
        h.part(n.box(0, 19.8, -57.6, -43.6), 0, 4.5),
        h.part(n.box(19.8, 28.4, -48.8, -47.2), 0, 4.5),
        lean(n.box(13.5, 28.4, -47.2, -41.9), 0, 7.0, 2.5, 72.4 - 90),
        lean(n.box(13.5, 28.4, -41.9, -40.8), 0, 7.0, 7.0, 72.4 + 90),
        # glazed foyer under its own roof, along the court
        lean(mix(N(28.4, -48.8), N(46, -48.8), Y(60.5, -21.5), Y(57.3, -20.4), N(41.2, -43.8), N(28.4, -43.8)), 0, 4.6, 1.2, 72.4 + 90),
        # north-east wing: flat half, then the high half with its leaning side
        h.part(y.box(79, 94.5, -27.5, -20.5), 0, 4.3),
        lean(y.box(73.7, 101, -20.5, -15.6), 0, 5.6, 1.9, 44.3 + 90),
        lean(y.box(75, 101, -22, -20.5), 0, 5.6, 5.6, 44.3 - 90),
        # south-east wing: ridge along it, porch on the court side
        lean(y.box(59.8, 63.5, -21.5, -4.3), 0, 5.8, 1.6, 44.3 + 180),
        lean(y.box(57.3, 59.8, -20.4, -4.3), 3.3, 4.2, .8, 44.3 + 180),
        lean(y.box(63.5, 73.7, -21.5, -4.3), 0, 5.8, 1.6, 44.3),
        h.part(y.box(73.7, 77, -15.6, -10.5), 0, 3.5),
        # storage building across the yard
        lean(n.box(51.5, 72.5, -78.8, -74), 0, 2.8, .6, 72.4 - 90),
    ]
    for o in (-17, -13, -9, -5):
        p.append(h.part(y.box(57.6, 57.9, o - .15, o + .15), 0, 3.4))
    log = [(56.8, -4.2), (59, -2.1), (62, -1.1), (66, -.7), (70, -.8), (73, -1.9), (76, -4.3), (79, -7.6)]
    for (a, b), (c, d) in zip(log, log[1:]):                                                       # the screen of logs
        k = ((c - a) ** 2 + (d - b) ** 2) ** .5
        s, t = -(d - b) / k * .2, (c - a) / k * .2
        p.append(h.part(y.ring([(a - s, b - t), (c - s, d - t), (c + s, d + t), (a + s, b + t)]), 0, 5))
    o = mix(N(0, -57.6), N(19.8, -57.6), N(19.8, -65.2), N(20.8, -65.2), N(20.8, -71.4), N(57, -71.4), N(57, -61), Y(79, -27.5), Y(94.5, -27.5),
            Y(94.5, -22), Y(101, -22), Y(101, -15.6), Y(77, -15.6), Y(77, -10.5), Y(73.7, -10.5), Y(73.7, -4.3), Y(57.3, -4.3), Y(57.3, -20.4),
            N(41.2, -43.8), N(28.4, -43.8), N(28.4, -40.8), N(13.5, -40.8), N(13.5, -43.6), N(0, -43.6))
    return {'o': [o, n.box(51.5, 72.5, -78.8, -74)], 'p': p, 'v': 265,
            'g': ['.........#.',
                  '#.#....###.',
                  '#.#..#####.',
                  '###.#######',
                  '#.#########',
                  '###.#.#.###',
                  '###.#.#.###']}
