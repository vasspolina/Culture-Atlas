"""Theatr Mwldan, Bath House Road, Cardigan: theatre and cinemas in a cluster of slate roofs by the Mwldan stream.

Outline: OpenStreetMap way 525950587, its west and north edges moved by up to 3 m to the walls seen in the lidar.
Heights: Welsh Government 1 m lidar, laid on the map with a shift of 3.5 m. The site is steep, so the blocks are
measured from the ground at their own foot: the big hall and the low gables from the car park to the north (ridge
14.2 m, hall roof cut off flat at 10.9 m further south), the entrance and the stone house beside it from the forecourt,
1 m lower (4.2 and 6.3 m). The hall's south end stands only about 7 m out of the slope, 4 m less than drawn here on
level ground. Checked on photographs of the entrance side, the north side and the aerial. Estimated: where the two
small ranges by the entrance meet. Ventilators, roof plant, sign and flagpoles are left out.
`along` runs east-north-east, `out` runs south-south-east, along the stream.
"""


def draw(h):
    s, p = h.site(63, 52.08594, -4.6607), h.part
    up = s.slope
    parts = [
        # big hall, north half with its full ridge
        p(s.box(2.8, 25.6, -10.5, 13.6), 0, 4.2), p(s.box(17, 25.6, -10.5, 13.6), 4.2, 8.4),
        up([(2.8, -10.5), (2.8, 13.6)], [(17, -10.5), (17, 13.6)], 4.2, 14.2),
        up([(25.6, -10.5), (25.6, 13.6)], [(17, -10.5), (17, 13.6)], 8.4, 14.2),
        p(s.box(8.8, 13.6, -9, -1), 4.2, 11.4), p(s.box(21.5, 25.6, -8, -1), 8.4, 11.4),       # boxes on both slopes
        # gable towards the car park
        p(s.box(2.8, 15.5, -14, -10.5), 0, 4.2), p(s.box(10.2, 15.5, -14, -10.5), 4.2, 6),
        up([(2.8, -14), (2.8, -10.5)], [(10.2, -14), (10.2, -10.5)], 4.2, 8.9),
        up([(15.5, -14), (15.5, -10.5)], [(10.2, -14), (10.2, -10.5)], 6, 8.9),
        # south half, cut off flat
        p(s.box(2.8, 7.4, 13.6, 20.3), 0, 4.2), up([(2.8, 13.6), (2.8, 20.3)], [(7.4, 13.6), (7.4, 20.3)], 4.2, 7.4),
        p(s.box(7.4, 25.5, 13.6, 30), 0, 7.4), p(s.box(12.4, 21.9, 13.6, 30), 7.4, 10.9), p(s.box(21.9, 25.5, 13.6, 30), 7.4, 8.4),
        up([(7.4, 13.6), (7.4, 30)], [(12.4, 13.6), (12.4, 30)], 7.4, 10.9),
        up([(25.5, 13.6), (25.5, 30)], [(21.9, 13.6), (21.9, 30)], 8.4, 10.9),
        p(s.box(11.5, 25.2, 30, 37.6), 0, 7.6), up([(11.5, 30), (11.5, 37.6)], [(18.6, 30), (18.6, 37.6)], 7.6, 11.4),
        up([(25.2, 30), (25.2, 37.6)], [(18.6, 30), (18.6, 37.6)], 7.6, 11.4),
        # two low gables to the north-west and the stone range across their south end
        p(s.box(-12.8, -6.6, -6.4, 4.2), 0, 6.2, 1.5, 'gabled'),
        p(s.box(-6.6, 2.8, -7, 4.2), 0, 7.5, 2.1, 'gabled'),
        p(s.ring([(-14.8, 3.6), (4, 3.6), (4, 11.4), (-13.4, 11.4)]), 0, 3.9),
        p(s.ring([(-14.8, 3.6), (4, 3.6), (4, 7), (-14.3, 7)]), 3.9, 5.5),
        up([(-14.8, 3.6), (5, 3.6)], [(-14.3, 7), (8, 7)], 5.5, 7.9),
        up([(-13.4, 11.4), (4, 11.4)], [(-14.3, 7), (8, 7)], 3.9, 7.9),
        # entrance hall and the wall along the road
        p(s.ring([(-13.4, 11.4), (4, 11.4), (5, 20.3), (3, 33), (-1.9, 34.2), (-10, 31.3)]), 0, 4.2),
        p(s.ring([(-13.4, 11.4), (-12.2, 11.4), (-9, 30), (-9, 31.7), (-10, 31.3)]), 4.2, 5.2),
        # stone house beside the forecourt
        p(s.box(-2, 7, 33, 37.4), 0, 6.3, 1.6, 'gabled'),
        p(s.box(-2.7, 4, 37.4, 44.3), 0, 6, 1.4, 'gabled'),
    ]
    return {'o': [s.ring([(-12.8, -6.4), (-6.6, -6.4), (-6.6, -7), (2.8, -7), (2.8, -14), (15.5, -14), (15.5, -10.5), (25.6, -10.5), (25.2, 37.6), (11.5, 37.6), (11.5, 30), (7.4, 30), (7.4, 20.3),
                          (5, 20.3), (3, 33), (7, 33), (7, 37.4), (4, 37.4), (4, 44.3), (-2.7, 44.3), (-1.9, 34.2), (-10, 31.3), (-13.4, 11.4), (-14.8, 3.6), (-12.8, 3.6)])],
            'p': parts, 'v': 12,
            'g': ['........#..',
                  '......####.',
                  '..########.',
                  '.##########',
                  '###########',
                  '#.......#.#',
                  '#########.#',
                  '#.#.#.#.###',
                  '#.#.#.#.###']}
