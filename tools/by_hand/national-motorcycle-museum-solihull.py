"""National Motorcycle Museum, Coventry Road, Bickenhill, Solihull: a chain of low brick pavilions round a lawn, each
under its own tiled pyramid, joined by lower ridged links; a much larger pyramid with a band of windows under its eaves
stands over the entrance, and a wide flat-roofed hall fills the south side.

Measured: all heights and the plan, from the Environment Agency's 1 m lidar surface above the car park (98.7 m above
sea), with the squares' sizes taken from the satellite picture. The two disagree by up to 3 m; the lidar was followed.
Estimated: the eaves, from the roof slopes.
Seen: the entrance (the big pyramid and the glazed front under it) and the whole from the air. The other sides are known
from the lidar and the air only. The sheds and the round tank on the east, and the small roof lights, are left out.

`along` runs a little north of east (bearing 84), `out` runs a little east of south, metres from h.site's point.
"""


def draw(h):
    s = h.site(84, 52.4444, -1.7069)
    part, box = h.part, s.box

    def pyramid(a, o, half, eave, top):
        return part(box(a - half, a + half, o - half, o + half), 0, top, round(top - eave, 2), 'pyramidal')

    def link(a0, a1, o0, o1, eave, top):
        return part(box(a0, a1, o0, o1), 0, top, round(top - eave, 2), 'gabled')
    south = 174
    p = [
        part(box(-38, -5.5, -30.5, 2), 0, 8.6, 5.4, 'hipped'),      # low tiled skirt round the entrance hall
        part(box(-33.4, -9.6, -27.4, -3.6), 4, 15.3, 8.5, 'pyramidal'),
        pyramid(11.3, -26.5, 10.8, 4.1, 10.5),                      # north side, west to east
        pyramid(38.2, -31.8, 10.6, 4.2, 11),
        pyramid(64, -37, 11, 4.3, 11.2),
        pyramid(70, -10.3, 10, 4.3, 11),                            # east side
        pyramid(75.3, 15.8, 10.6, 4.3, 11),
        pyramid(-3.2, 17.6, 10.8, 4.3, 10.6),                       # south side
        pyramid(23.4, 16.8, 10.6, 4.3, 10.8),
        pyramid(48.5, 16.8, 10.6, 4.3, 10.9),
        link(-8, 9, -31.5, -23, 3.8, 6.1),
        link(14, 35, -36.5, -28, 3.8, 6.6),
        link(42, 60, -43, -34, 3.8, 6.0),
        link(67, 76.5, -34, -14, 3.8, 6.2),
        part(box(70, 93, -8.5, 0), 0, 6.2, 2.4, 'hipped'),
        link(71.5, 80, -6, 12, 3.8, 6.6),
        part(box(74, 102, 5.5, 16.5), 0, 7, 3.2, 'hipped'),
        link(-3, 76, 19, 28, 3.8, 6.6),
        link(-14.5, -5.5, -2, 14, 3.8, 5.8),
        part(box(-6, 58, 2.5, 9), 0, 4.5),                          # north gallery along the lawn
        part(s.ring([(27.3, 21.6), (88.5, 21.6), (88.5, 45), (38.7, 45), (38.7, 38.3), (33.2, 32.3), (27.3, 32.3)]), 0, 6.3),
        [[box(38.7, 93, 45, 50.5)], 0, 5.7, 1.9, 'skillion', south, 0],
        [[box(88.5, 93, 21.6, 45)], 0, 5.7, 1.9, 'skillion', 84, 0],
        part(s.ring([(23, 27), (27.3, 27), (27.3, 32.3), (33.2, 32.3), (38.7, 38.3), (38.7, 50.5), (33, 50.5), (33, 40), (28, 36), (23, 36)]), 0, 4.4),
        pyramid(26.8, 46.6, 6.4, 3.5, 7.4),
    ]
    outline = s.ring([(-38, -30.5), (.5, -30.5), (.5, -37.3), (27.6, -37.3), (27.6, -42.4), (53, -42.4), (53, -48), (75, -48), (75, -26),
                      (76.5, -26), (76.5, -20.3), (80, -20.3), (80, -8.5), (93, -8.5), (93, 0), (80, 0), (80, 5.5), (102, 5.5), (102, 16.5),
                      (93, 16.5), (93, 50.5), (33.2, 50.5), (33.2, 53), (20.4, 53), (20.4, 40.2), (23, 40.2), (23, 28.4), (-14, 28.4),
                      (-14.5, 2), (-38, 2)])
    court = s.ring([(-5.5, -23), (.5, -23), (.5, -15.7), (22.1, -15.7), (22.1, -28), (27.6, -28), (27.6, -21.2), (48.8, -21.2), (48.8, -34),
                    (53, -34), (53, -26), (67, -26), (67, -20.3), (60, -20.3), (60, -.3), (71.5, -.3), (71.5, 5.2), (64.7, 5.2), (64.7, 19),
                    (59.1, 19), (59.1, 6.2), (58, 6.2), (58, 2.5), (-5.5, 2.5)])
    # The entrance side: the great pyramid over its band of windows, the smaller ones in a row to the right.
    mark = ['...#.......',
            '..###......',
            '.#####.....',
            '#######.#..',
            '#.#.#.#####',
            '###########',
            '###########',
            '#.#.#.#.##.',
            '#.#.#.#.##.']
    return {'o': [outline, court], 'p': p, 'v': 38, 'g': mark}
