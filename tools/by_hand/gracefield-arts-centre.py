"""Gracefield Arts Centre, 28 Edinburgh Road, Dumfries: a red sandstone villa turned into a public gallery in 1951.

Two storeys under steep slate roofs: ranges round a small flat well, with gables on every side, a two-storey bay window under
the eastern front gable, and a lower service wing with two ridges on the east. The studios in the grounds are separate and not drawn.
Measured: the plan of the walls and all levels (Scottish Government 50 cm lidar, phase 3, above the car park in front, 16.9 m
above sea), which agrees with the Esri aerial: ridges 9.8 to 9.9 m, eaves 6.3 to 6.6, east wing 7.1 with eaves at 5.5, lean-to 2.8
to 4.4. OpenStreetMap's outline lies 1 to 2 m too far north and turns the north-east corner into a block it has not got.
Read off the photographs: the bay window's cut corners and which way each gable faces.
A guess: how the roofs meet above the well, where the survey and the aerial are blurred.
Left out: bargeboards, finials, chimneys, windows, the roof lights, the small lamp-lit entrance and the cabins beside it.

`along` runs east, `out` south to the car park, in metres.
"""


def draw(h):
    b = 90
    s = h.site(b, 55.0741, -3.6075)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    bay = [(-6.0, 11.0), (-6.0, 11.4), (-5.4, 12.1), (-2.9, 12.1), (-2.3, 11.4), (-2.3, 11.0)]
    p = [
        # The well in the middle and the four ranges round it.
        box(-9.0, -1.6, 2.0, 5.0, 0, 7.3),
        box(-15.6, -5.0, -3.7, 3.4, 0, 9.7, 3.4, 'gabled', 180),
        box(-15.6, -8.5, -.2, 10.4, 0, 9.7, 3.4, 'gabled', 90),
        box(-8.4, -1.9, -4.1, 2.6, 0, 9.8, 3.3, 'gabled', 90),
        box(-12.0, -4.2, 3.0, 10.7, 0, 9.7, 3.4, 'gabled', 180),
        box(-7.7, -.7, 4.8, 11.0, 0, 9.9, 3.3, 'gabled', 90),
        part(s.ring(bay), 0, 7.0),
        # The east wing: two ridges side by side; the lean-to round its corner.
        box(-1.9, 7.0, -3.4, 1.6, 0, 7.1, 1.7, 'half-hipped', 180),
        box(-1.9, 7.0, 1.2, 5.6, 0, 7.0, 1.5, 'gabled', 180),
        box(1.6, 7.0, -5.5, -3.4, 0, 4.4, 1.6, 'skillion', 0),
        box(7.0, 8.4, -5.5, 1.9, 0, 4.2, 1.2, 'skillion', 90),
    ]
    outline = [(-15.6, -3.7), (-8.4, -3.7), (-8.4, -4.1), (-1.9, -4.1), (-1.9, -3.4), (1.6, -3.4), (1.6, -5.5), (8.4, -5.5),
               (8.4, 1.9), (7.0, 1.9), (7.0, 5.6), (-.7, 5.6), (-.7, 11.0), (-2.3, 11.0), (-2.3, 11.4), (-2.9, 12.1),
               (-5.4, 12.1), (-6.0, 11.4), (-6.0, 11.0), (-7.7, 11.0), (-7.7, 10.7), (-8.5, 10.7), (-8.5, 10.4), (-15.6, 10.4)]
    mark = ['...........',
            '..#....#...',
            '.###..###..',
            '##########.',
            '#.#####.###',
            '###########',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '####.######',
            '####.######',
            '...........']
    # From the car park.
    return {'o': [s.ring(outline)], 'p': p, 'v': 20, 'g': mark}
