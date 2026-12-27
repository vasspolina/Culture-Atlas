"""Araluen Arts Centre, the main building of the Araluen Cultural Precinct, Larapinta Drive, Alice Springs (opened 1984).

A theatre with a tall ridged stage tower and a long auditorium roof falling away from it to the north, in the middle of low
gallery wings under wide sloping metal roofs. From Peter Forrest's photographs of October 1984 from the west and the
north-east (Northern Territory Library, PH0104/0005 and PH0104/0002) and Esri's satellite picture, which gives the plan and
the later east wing; the plan agrees with OpenStreetMap's outline. No height is published: 19.5 m for the tower is
scaled from the west photograph against the length of the tower in the satellite picture. The south side and the east wing are seen
only from above. The other buildings of the precinct (the Museum of Central Australia, the aviation hangars, the
Kookaburra memorial) are separate and not drawn. `along` runs east (99 degrees), `out` runs south.
"""


def draw(h):
    s = h.site(99, -23.70155, 133.862571)
    N, E, S, W = 9, 99, 189, 279
    p = []

    def add(pts, top, roof=0, down=None, base=0):
        q = h.part(s.ring(pts), base, top, roof, 'skillion' if roof else '')
        q[5] = down
        p.append(q)

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    # The auditorium, falling to the north, and the stage tower with its uneven ridge.
    add(box(-15.7, 6.4, -24.4, 0), 14.5, 9.0, N)
    add(box(-15.7, 6.4, 0, 7), 19.5, 3.0, N)
    add(box(-15.7, 6.4, 7, 11.6), 19.5, 2.6, S)
    # The skirt of roof round it, west, south and east.
    add([(-15.7, -10), (-15.7, 11.6), (-20, 21), (-28.5, 24), (-28.5, -2)], 11.0, 7.2, W)
    add([(-15.7, 11.6), (6.4, 11.6), (18.5, 31), (-19.7, 31), (-20, 21)], 11.0, 7.2, S)
    add([(6.4, -10), (6.4, 11.6), (18.5, 31), (18.5, 36), (24.3, 36), (24.3, 4), (17, 0), (14, -8)], 11.0, 7.2, E)
    # The north-west wing, the links and the low roof beside it.
    add(box(-51, -23, -18.5, -10.4), 6.5, 2.4, N)
    add(box(-51, -23, -10.4, 3), 6.5, 3.0, S)
    add(box(-23, -15.7, -19.5, -8), 4.2)
    add(box(6.4, 14.5, -20, -8), 4.2)
    add(box(-37, -28.5, 3, 13), 4.0)
    # The north-east wing and the later leg to the south.
    add(box(14.5, 49, -21, -12), 6.5, 2.6, N)
    add(box(14.5, 49, -12, 0.5), 6.5, 3.0, S)
    add(box(35, 42, 0.5, 18.5), 6.2, 2.4, W)
    add(box(42, 49, 0.5, 18.5), 6.2, 2.4, E)
    # The stores at the back.
    add(box(10.5, 18.5, 31, 40.5), 4.4)
    o = s.ring([(-51, -18.5), (-23, -19.5), (-15.7, -19.5), (-15.7, -24.4), (6.4, -24.4), (6.4, -20), (14.5, -21), (49, -21), (49, 18.5),
                (35, 18.5), (35, 0.5), (17, 0.5), (24.3, 4), (24.3, 36), (18.5, 40.5), (10.5, 40.5), (10.5, 31), (-19.7, 31), (-20, 21),
                (-28.5, 24), (-28.5, 13), (-37, 13), (-37, 3), (-51, 3)])
    mark = ['....#......',
            '...###.....',
            '...###.....',
            '...####....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '###########']
    # Seen from Larapinta Drive to the north-east, as in the 1984 photograph.
    return {'o': [o], 'p': p, 'v': 228, 'g': mark}
