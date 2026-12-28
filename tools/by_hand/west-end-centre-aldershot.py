"""West End Centre, 48 Queens Road, Aldershot: a pair of Victorian brick board schools (1873 in the Theatres Trust's record; the borough's
heritage survey says 1880s), used as an arts centre since 1975.

Three steep gabled halls stand end-on to Queens Road, joined by a cross range of the same height behind the entrance court. In the angles
sit two small gabled porches and the glazed entrance canopy on blue posts. Behind the cross range the middle hall runs on with low
lean-tos, the west hall has a second hall beside it, and a fourth, shorter gabled block closes the west end of the street front.

Sources: photographs of the street front from both ends and square on (stock, CAMRA, tourism and council pages), Esri aerial, Environment
Agency 1 m lidar, OpenStreetMap's outline. Measured in the lidar, above the forecourt: ridges of the halls 8.2 to 8.5 m, their eaves about
4.4, porches 5.5, canopy 5.2, rear block 3.9, the west block 8.7; and the plan of every roof. Estimated: eaves of the west block, the division of
the rear lean-tos, the canopy's posts. The back is known only from above. Left out: roof turret, chimneys, bargeboards, front steps.

Frame: h.site(76.5) at 51.24796, -0.76965: `along` runs east-north-east with Queens Road, `out` south away from it, in metres.
"""


def draw(h):
    s = h.site(76.5, 51.24796, -0.76965)
    P, b, r = h.part, s.box, s.ring

    def roof(a0, a1, o0, o1, eaves, ridge, down=76.5, shape='gabled', base=0):
        q = P(b(a0, a1, o0, o1), base, ridge, round(ridge - eaves, 2), shape)
        q[5] = down                                       # 76.5: ridge runs back from the street; 166.5: along it
        return q

    p = [roof(12.5, 20.4, -15, 21, 4.4, 8.4),             # east hall
         roof(-1.9, 5.5, -13.8, -4.2, 4.4, 8), roof(-1.9, 5.5, -4.2, 16.6, 5, 8.4),      # middle hall
         roof(-16.6, -9.7, -14.4, 19.3, 4.5, 8.2),        # west hall
         roof(-23, -16.6, 2, 19.3, 4.8, 8.3),             # second west hall
         roof(-13.2, 16.4, -8.6, .2, 4.4, 8.5, 166.5),    # cross range
         roof(-23.6, -17, -13.2, -5.3, 5.3, 8.7),
         roof(-11.2, -7.7, -12.6, -7.5, 3.5, 5.6), roof(9.6, 13, -12.6, -7.5, 3.5, 5.4),  # porches
         roof(-7.4, -2.3, -14, -8.4, 2.9, 5.2, 76.5, 'gabled', 2.6),                      # canopy
         roof(-8.3, -1.9, .2, 20.6, 3.1, 5.1, 256.5, 'skillion'), roof(-6.4, -1.9, -.4, 3.6, 5, 6.5, 166.5),
         P(b(-1.9, 8.9, 16.6, 20.6), 0, 3.9), roof(5.5, 10.8, 0, 7, 4.8, 6.3)]
    p += [P(b(a - .12, a + .12, -13.9, -13.6), 0, 2.6) for a in (-7.2, -2.5)]
    o = [(-23.6, -13.2), (-17, -13.2), (-16.6, -14.4), (-9.7, -14.4), (-7.4, -14), (-2.3, -14), (5.5, -13.8), (5.5, -8.6), (9.6, -8.6), (9.6, -12.6), (12.5, -12.6), (12.5, -15), (20.4, -15),
         (20.4, 21), (12.5, 21), (12.5, 0), (10.8, 0), (10.8, 7), (5.5, 7), (5.5, 16.6), (8.9, 16.6), (8.9, 20.6), (-8.3, 20.6), (-9.7, 19.3), (-23, 19.3), (-23, 2), (-16.6, 2),
         (-16.6, -5.3), (-23.6, -5.3)]
    return {'o': [r(o)], 'p': p, 'v': 145, 'g': [
        '.#.......#.',
        '###.....###',
        '###..#..###',
        '#####.#####',
        '#.##...##.#',
        '#.#######.#',
        '#.#.#.#.#.#',
        '###.#.#.###']}
