"""Warwick Arts Centre, University of Warwick, Coventry: the theatre of 1974 (Renton Howard Wood Associates) with its brick
fly tower, the stepped concert hall added in 1981 (Butterworth Hall), and the 2021 front by Ellis Williams Architects: a
gold-coloured wall and rounded colonnade with pale cinema boxes standing up behind it. (Dates: the architects' page,
Theatres Trust database.)

Measured: the plan, from OpenStreetMap (way 45841793); every roof level, and the place of the towers and upper steps, from
the Environment Agency's open 1 m lidar, which already shows the 2021 front. Heights are above the pavement in front of that
front (87.7 m above sea; the square on the far side lies about 1.2 m lower): gold rim 7.3 m, pale boxes 11.7 to 14.4, fly tower
21.2, auditorium 13 to 13.9 (drawn level), concert hall in steps of 9.6, 11.9 and 14.3. Satellite picture of 13 May 2025 for shapes.
Estimated: the number and depth of the fins, the height of the glazed wall behind them, the foyer's sawtooth roof (drawn as
level steps). Left out: plant on the roofs, the sculpture in the square.
Seen: the 2021 front from the south and west; the concert hall and the tower in earlier photographs from the road and the
square; all from the air. The ground is drawn level.

`along` runs north-east (bearing 46), `out` runs south-east, metres from h.site's point.
"""


def draw(h):
    s = h.site(46, 52.38, -1.56138)
    part, box, ring = h.part, s.box, s.ring
    rim = [(-70.8, -17), (-71.5, 30), (-66, 38), (-58.5, 46.8), (-52, 50.3), (-45, 51), (-38, 50.6), (-36, 48.5)]

    def sloped(r, top, drop, falls):
        return [[r], 7.3, top, drop, 'skillion', falls, 0]
    p = [
        # the 2021 front: glazed wall under the rounded rim, then the roofs behind it
        part(ring([(-70.8, -17), (-71.3, 28), (-69, 30), (-64, 37), (-57, 44.8), (-51, 48.2), (-38, 48.6), (-30, 40), (-30, -2), (-46, -13)]), 0, 6.4),
        part(ring(rim + [(-30, 40), (-30, -2), (-46, -13), (-57, -14)]), 6.4, 7.3),
        part(ring([(-70.8, -17), (-60, -26.5), (-55, -25), (-55, -14)]), 0, 6.9),           # plant yard on the north, behind the wall
        part(box(-69.5, -39, -13, 3), 7.3, 9.3),
        part(box(-69.5, -56, 3, 13), 7.3, 10), part(box(-69.5, -56, 13, 20.5), 7.3, 11.5),
        sloped(box(-55.5, -36, 3, 20.3), 14, 1.4, 46),                                      # pale boxes
        sloped(ring([(-69, 20.5), (-57, 20.5), (-57, 37), (-61, 37), (-69, 30)]), 11.7, 1.3, 136),
        part(box(-57, -40, 20.3, 23), 7.3, 12.3),
        sloped(ring([(-57, 23), (-39.5, 23), (-39.5, 48.6), (-51, 48.2), (-57, 44.8)]), 14.4, .7, 316),
        # theatre
        part(ring([(-44, -23), (-44, -36.5), (-30, -48.5), (6, -48.5), (10, -44), (10, -23), (-12, -1), (-28, -1), (-44, -14)]), 0, 8.5),
        part(ring([(-21.5, -44), (7, -44), (9, -41), (9, -25), (-14, -3), (-27, -4), (-21.5, -25)]), 8.5, 9.7),
        part(ring([(-54, -25.5), (-54, -31), (-48, -36), (-44, -36.5), (-44, -20), (-50, -20)]), 0, 4.8),
        part(ring([(-23.5, -48.5), (-15, -57), (-3, -57), (6, -48.5)]), 0, 4.4),
        part(ring([(6, -48.5), (12.5, -54), (12.5, -25), (6, -12)]), 0, 6.1),
        part(ring([(12.5, -54), (18, -58), (18, -26), (12.5, -21)]), 0, 5),
        part(ring([(18, -58), (21.5, -61), (22, -31), (20, -25), (18, -26)]), 0, 3.6),
        part(ring([(-37.5, -20.5), (-33, -20.5), (-20, -32.5), (-17, -32.5), (-9, -23), (-9, -19.5), (-22.5, -5), (-26, -5), (-37.5, -17.5)]), 0, 13.3),
        part(ring([(-39.5, -29.5), (-31, -37), (-21.5, -37), (-21.5, -31), (-33, -20.5), (-39.5, -20.5)]), 0, 21.2),     # fly tower
        # foyer towards the square, stepping down, and the studio block east of it
        part(ring([(-36, -7), (-28, -3), (-18, -1), (-13, 13), (-13, 17), (-36, 20)]), 0, 7.4),
        part(ring([(-18, -1), (-12, -1), (-2, -4), (-2, 13), (-13, 13)]), 0, 6.2),
        part(ring([(-2, -7), (6, -12), (6, 13), (-2, 13)]), 0, 4.9),
        part(ring([(6, -4), (10, 4), (18, 13), (11, 13), (5, 20), (-2, 13), (6, 13)]), 0, 3.7),
        part(ring([(6, -12), (27.5, -31.5), (34, -25), (34, -9), (20.5, 4), (10, 4), (6, -2)]), 0, 3.4),
        part(ring([(6, -12), (26, -28), (30.5, -22), (30.5, -9), (18, 3), (10, 3), (6, -2)]), 3.4, 5.9),
        part(ring([(12.5, -18.5), (18.5, -24), (21, -21), (21, -14.5), (14, -14.5)]), 5.9, 7.7),
        # concert hall, stepping up to the middle
        part(ring([(-36, 20), (-30, 15), (-20, 15), (-6, 24.5), (4, 33), (8, 33), (8, 55), (4, 56), (-1, 60.5), (-24, 60.5), (-36, 50)]), 0, 9.6),
        part(ring([(-6, 24.5), (1, 25.5), (9.5, 34), (4, 33)]), 0, 3.1),
        part(ring([(-1, 35), (4, 33), (13, 33), (13, 55), (4, 56), (-2, 58)]), 0, 10.6),
        part(ring([(-28, 37), (-21, 30), (-6.5, 30), (-1, 35), (4, 41), (4, 47.5), (-3, 59.5), (-14, 59.5), (-28, 46)]), 9.6, 11.9),
        part(ring([(-20, 45.5), (-13.4, 38.3), (-4.4, 36.5), (-.8, 38.3), (-.8, 46.4), (-9.4, 56), (-20, 56)]), 11.9, 14.3),
        part(box(13, 26, 33, 47.5), 0, 9.5),                                                # its east wing
        part(box(13, 26, 47.5, 56), 0, 7),
    ]
    # fins of the colonnade, evenly round the curve
    run, step, left = rim[1:7], 3.3, .3
    for (a0, o0), (a1, o1) in zip(run, run[1:]):
        d = ((a1 - a0) ** 2 + (o1 - o0) ** 2) ** .5
        while left < d:
            a, o = a0 + (a1 - a0) * left / d, o0 + (o1 - o0) * left / d
            u, v = (a1 - a0) / d, (o1 - o0) / d
            p.append(part(ring([(a, o), (a + .5 * u, o + .5 * v), (a + .5 * u + 1.2 * v, o + .5 * v - 1.2 * u), (a + 1.2 * v, o - 1.2 * u)]), 0, 6.4))
            left += step
        left -= d
    outline = ring(rim + [(-24, 60.5), (-1, 60.5), (4, 56), (26, 56), (26, 33), (8, 33), (1, 25.5), (-5.5, 24.5), (-13, 17), (-9, 13), (-2, 13),
                          (5, 20), (11, 13), (18, 13), (10, 4), (20.5, 4), (34, -9), (34, -25), (27.5, -31.5), (20, -25), (22, -31), (21.5, -61),
                          (6, -48.5), (-3, -57), (-15, -57), (-23.5, -48.5), (-30, -48.5), (-48, -36), (-54, -31), (-54, -25), (-60, -26.5)])
    # The 2021 front: the pale box standing behind the row of gold fins.
    mark = ['....#####..',
            '....#####..',
            '##..#####..',
            '##..#####..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 350, 'g': mark}
