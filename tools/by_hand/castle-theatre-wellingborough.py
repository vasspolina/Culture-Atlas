"""The Castle, Wellingborough: a brick theatre under great tiled roofs, on Castle Way.

A tall gabled fly tower stands across the north end. From its south side the auditorium's roof runs down like a barn's,
steep near the ridge and flatter towards the eaves, and on the west it sweeps on almost to the ground around the foot of
the tower. A lower gable stands before it on the entrance side, a gabled stair and dressing-room wing east of the tower.

Measured: the outline (OpenStreetMap way 280858428) and all ridges, breaks and eaves (Environment Agency 1 m lidar),
above the lowest ground, which is on the west; the entrance side lies about 1.5 m higher. Estimated from photographs of the
west, south-west and east sides: how far the roofs reach past the walls. The entrance end is partly under trees. The brick
museum that touches it on the south is not drawn, nor the yard wall on the east.

`along` runs with the fly tower to the east-north-east (bearing 79), `out` to the south-south-east.
"""

B = 79


def draw(h):
    s = h.site(B, 52.30009, -0.688029)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        p.append([[s.box(a0, a1, o0, o1)], base, top, roof, shape, None, across])

    def lean(a0, a1, o0, o1, base, low, high, way):
        """A roof in one slope, falling towards `way` (0 = along, 90 = out)."""
        p.append([[s.box(a0, a1, o0, o1)], base, high, round(high - low, 2), 'skillion', (B + way) % 360, 0])

    # The fly tower: brick walls, the roof reaching past them.
    box(-13.4, 11.6, -21.8, -10, 0, 20.4)
    box(-14.7, 12.7, -22.9, -9.5, 20.2, 27.1, 6.7, 'gabled')
    # The auditorium roof: two slopes each side of the ridge.
    lean(-11, -1.7, -10, 15.3, 0, 11.1, 20, 180)
    lean(-1.7, 6.4, -10, 15.3, 0, 11.7, 20, 0)
    lean(6.4, 10, -10, 15.3, 0, 9.4, 11.7, 0)
    lean(10, 11.2, -5.5, 15.3, 8.2, 8.6, 9.4, 0)
    lean(-12.4, -11, 3, 15.3, 0, 10.2, 11.1, 180)
    lean(-14.9, -12.4, 3, 15.3, 8.3, 8.7, 10.2, 180)
    # On the west it runs on down, past the foot of the tower.
    lean(-20.4, -11, -10, 3, 0, 5.2, 11.1, 180)
    lean(-20.4, -13.4, -21.3, -10, 0, 5.2, 9.6, 180)
    lean(-21.5, -20.4, -21.7, 3.3, 4.2, 4.5, 5.2, 180)
    # The terrace in front of the south-west wall.
    box(-20.9, -12.4, 3, 16.5, 0, 2.1)
    # The lower gable on the entrance side, and the covered link beyond it.
    box(-12, 6.6, 15.3, 20.6, 0, 7.2)
    box(-12.9, 7.6, 15.3, 21.4, 7, 16.9, 9.6, 'gabled', 1)
    box(-12.8, -7, 21.4, 25.6, 0, 8.6, 2.6, 'gabled', 1)
    # The wing east of the tower, with its lower roofs to the south.
    box(12.6, 25.6, -20.8, -11.2, 0, 12.2)
    box(12.6, 26.4, -21.6, -10.8, 12, 16.9, 4.7, 'gabled')
    lean(10, 17, -11.2, -5.4, 0, 8, 12.2, 90)
    lean(17, 24.6, -11.2, -6.8, 0, 5, 7.6, 90)

    outline = s.ring([(-20.9, -21.8), (25.6, -21.8), (25.6, -11.2), (24.6, -6.8), (17, -6.8), (17, -5.4), (10.6, -5.4), (10.6, 15.3),
                      (6.6, 15.3), (6.6, 20.6), (-7, 20.6), (-7, 25.6), (-12.8, 25.6), (-12.8, 16.5), (-20.9, 16.5)])
    # From the west: the gabled tower at the left, the long roof sweeping down beside it.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '#####......',
            '#.#.######.',
            '#.#.#######',
            '#.#.#######',
            '###########',
            '#######...#',
            '#.#.#.###.#',
            '###########']
    # From Castle Way on the west, looking at the tower's gable and along the big roof.
    return {'o': [outline], 'p': p, 'v': 55, 'g': mark}
