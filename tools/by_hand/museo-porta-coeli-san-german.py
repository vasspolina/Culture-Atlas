"""Museo de Arte Religioso Porta Coeli, San German: the white chapel of a lost Dominican convent on top of its brick stair.

The convent chapel, 17th century, now a museum of religious art. The convent beside it is a ruin; one tall broken wall of it
still stands at the north corner of the front.
Measured: the plan of nave and sanctuary, from OpenStreetMap's outline and Esri's aerial picture, which agree to about 1 m
(front 13 m wide, nave 23 m long). Read from photographs, scaled by that width of the front: eaves 5.4 m, gable 8.4 m, bell gable
10 m, the door, the stair (about 24 risers, 4.1 m). Seen in photographs: the front, the north-west corner and the south side.
Estimated: the sanctuary's height (an old slide shows its wall standing higher than the nave's), the depth of the stair, the
back of the terrace, which in truth is the top of a hill and is drawn here as a level platform. Of the ruin only the tall
wall is drawn. The record's pin lies about 460 m to the north-west, so everything is measured from a fixed point.

`along` runs east from the front to the sanctuary, `out` runs south to the street.
"""


def draw(h):
    s = h.site(91.7, 18.0820, -67.0409)
    T = 4.1                                   # the terrace over the plaza
    p = []

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    def roof(ring, base, top, rise, shape, fall=None):
        p.append([[ring], base, top, rise, shape, fall, 0])

    # The terrace in two levels: the strip along the street, and the ground the chapel stands on.
    low = s.ring([(-23, 6.3), (17, 6.3), (17, 14), (-26, 14), (-26, 9.5)])
    flat(low, 2.2)
    flat(s.box(-23, 16, -13, 9.5), T)
    # The stair, widening to the south as it comes down.
    n = 8
    for i in range(n):
        a = -33 + 10 * i / n
        w = 11.5 - 5.5 * i / n
        flat(s.box(a, -23, -7.2, w), round(T * (i + 1) / n, 2) if i < n - 1 else T - 0.15)
    # The white wall that steps down beside it.
    flat(s.ring([(-23, 6.0), (-22.2, 6.6), (-27.4, 9.6), (-28.0, 9.0)]), T + 0.3)
    flat(s.ring([(-28.0, 9.0), (-27.4, 9.6), (-32.4, 12.4), (-33.0, 11.8)]), 2.6)
    # The front, a gable a little higher than the roof behind it, with a pier at each end.
    roof(s.box(-21.6, -20.7, -6.6, 6.4), T, T + 8.4, 3.0, 'gabled', 181.7)
    for o in (-6.6, 5.8):
        flat(s.box(-21.8, -20.7, o, o + 0.7), T + 6.0, T)
    # The bell gable: two posts, the opening between them, a round head.
    flat(s.box(-21.6, -20.8, -0.95, 0.75), T + 8.6, T + 7.6)
    for o in (-0.85, 0.3):
        flat(s.box(-21.6, -20.8, o, o + 0.35), T + 9.5, T + 8.6)
    roof(s.box(-21.6, -20.8, -0.85, 0.65), T + 9.5, T + 10.1, 0.6, 'round', 181.7)
    # The stone door case.
    for o in (-1.9, 1.1):
        flat(s.box(-21.95, -21.6, o, o + 0.6), T + 4.3, T)
    flat(s.box(-22.05, -21.6, -2.1, 1.9), T + 4.9, T + 4.3)
    # Nave, and the narrower sanctuary behind it.
    roof(s.box(-20.7, 2.3, -6.6, 6.4), T, T + 7.9, 2.9, 'gabled', 181.7)
    roof(s.box(2.3, 14, -3.6, 4.2), T, T + 8.0, 1.8, 'gabled', 181.7)
    # The broken convent wall at the north corner.
    for o0, o1, top in ((-12.0, -6.7, 4.4), (-11.4, -6.7, 5.4), (-10.8, -7.3, 6.4), (-10.0, -8.2, 7.1)):
        flat(s.box(-19.9, -19.0, o0, o1), T + top, T)
    ground = s.ring([(-33, -7.2), (-23, -7.2), (-23, -13), (16, -13), (16, 6.3), (17, 6.3), (17, 14), (-26, 14), (-33, 11.8)])
    mark = ['.....#.....',
            '....#.#....',
            '....###....',
            '...#####...',
            '.####.####.',
            '###########',
            '####...####',
            '####...####',
            '####...####',
            '...........',
            '###########']
    # Seen from the plaza at the foot of the stair, a little from the south.
    return {'o': [ground], 'p': p, 'v': 72, 'g': mark}
