"""CDAN, Centro de Arte y Naturaleza, Huesca (Rafael Moneo; commissioned 1999, building works to 2004, opened January
2006, as the museum's own room sheet says).

One tall hall inside a waving concrete wall, its glazed roof sunk behind the top of the wall, and on the east side a
cluster of plain flat-roofed blocks: a tall one to the north with a small raised box, the rest low, with the entrance.
Measured: the walls, wave by wave, from the Spanish cadastre over the state aerial photograph; the heights from the
state lidar (coarse, 2.5 and 5 m cells), checked against an aerial view on cdan.es and photographs on
huescaturismo.com. Estimated: which height belongs to which block of the east side, to about half a metre, and the
small sunk yard between the northern blocks. Heights are above the vineyard; the moat round the hall, about 1.5 m
deeper, is left out, with the vents on the roofs. OpenStreetMap maps only the grounds.

`along` runs east, `out` runs south.
"""

WAVE = [(5.9, 6.3), (5.9, 9.5), (5.5, 11.2), (4.9, 12.2), (3.6, 13.2), (2.9, 13.6), (1.9, 13.6), (0.7, 13.4), (-0.1, 13.1),
        (-0.7, 13.4), (-2.0, 14.6), (-3.1, 15.6), (-4.1, 15.9), (-5.2, 16.0), (-6.2, 15.7), (-7.3, 14.9), (-8.3, 13.6),
        (-10.3, 12.8), (-11.2, 11.9), (-11.6, 10.7), (-14.1, 10.6), (-14.1, 9.9), (-14.8, 9.0), (-15.8, 8.7), (-16.8, 7.9),
        (-17.2, 6.7), (-17.3, 5.7), (-17.7, 4.0), (-18.6, 2.8), (-19.1, 1.6), (-19.2, 0.0), (-18.7, -1.6), (-18.2, -2.8),
        (-17.6, -3.3), (-16.2, -4.1), (-15.4, -4.8), (-15.4, -5.9), (-15.8, -6.9), (-15.7, -7.5), (-15.2, -8.2),
        (-14.4, -8.8), (-13.1, -9.2), (-11.9, -9.5), (-10.6, -9.5), (-10.6, -11.9), (-8.9, -12.0), (-8.0, -12.5),
        (-7.0, -14.1), (-6.1, -14.7), (-4.8, -14.9), (-3.7, -14.9), (-3.0, -14.6), (-2.2, -13.9), (-1.2, -12.8),
        (-0.1, -12.6), (1.0, -12.2), (1.6, -11.5), (1.7, -9.5)]
EAST = [(4.6, -9.5), (4.6, -2.4), (9.8, -2.4), (9.8, 6.3)]


def draw(h):
    s = h.site(90, 42.1507, -0.4288)
    part = h.part
    inner = [(-5.5 + (a + 5.5) * 0.93, 0.5 + (o - 0.5) * 0.93) for a, o in WAVE]
    p = [
        part(s.ring(WAVE + EAST), 0, 7.6),                                     # the hall and its glazed roof
        part(s.ring(WAVE + inner[::-1]), 7.6, 8.5),                            # the wall standing round it
        # The north blocks.
        part(s.box(5.6, 12.4, -27.2, -11.0), 0, 6.0),
        part(s.box(5.6, 12.4, -27.2, -23.2), 6.0, 8.5),
        part(s.box(5.6, 6.5, -23.2, -14.6), 6.0, 8.5),
        part(s.box(10.2, 12.4, -23.2, -17.0), 6.0, 9.4),                       # the raised box
        part(s.box(3.9, 11.8, -14.6, -2.4), 0, 6.9),
        part(s.box(12.4, 17.9, -27.1, -24.0), 0, 5.0),
        part(s.box(15.4, 17.9, -24.0, -13.6), 0, 5.0),
        part(s.box(12.4, 15.4, -17.4, -13.6), 0, 5.0),
        part(s.box(12.4, 15.4, -24.0, -17.4), 0, 2.6),                         # the sunk yard
        # The low blocks round the entrance.
        part(s.ring([(11.8, -13.6), (17.8, -13.6), (17.8, -12.7), (20.4, -12.7), (20.3, -8.6), (21.6, -8.3), (21.6, 4.0),
                     (18.6, 4.0), (18.6, 11.0), (20.9, 11.1), (20.8, 15.2), (11.5, 15.1), (11.5, 13.1), (7.4, 13.1),
                     (7.4, 6.3), (9.8, 6.3), (9.8, -2.4), (11.8, -2.4)]), 0, 4.0),
        part(s.ring([(21.6, -8.3), (23.9, -7.7), (22.9, -2.4), (21.6, -2.4)]), 0, 3.0),   # the glass cafe
        part(s.box(18.0, 28.6, 3.9, 9.7), 0, 4.6),
    ]
    outline = [s.ring(WAVE + [(3.9, -9.5), (3.9, -11.0), (5.6, -11.0), (5.7, -27.3), (17.9, -27.1), (17.8, -12.7), (20.4, -12.7),
                              (20.3, -8.6), (23.9, -7.7), (22.9, -2.4), (22.0, -2.4), (22.0, 3.9), (28.6, 4.0), (28.5, 9.7),
                              (18.6, 9.7), (18.6, 11.0), (20.9, 11.1), (20.8, 15.3), (11.5, 15.1), (11.5, 13.1), (7.4, 13.1), (7.4, 6.5)])]
    # The waving wall seen from above, with the blocks at its side.
    mark = ['.......####',
            '...##..#..#',
            '.######.#.#',
            '.#....###.#',
            '##.##..#..#',
            '#..###.#.##',
            '#..###.#.##',
            '##.....#.#.',
            '.##...##.##',
            '..##.##.#..',
            '...###..##.']
    # From the vineyard to the north-west, along the waves.
    return {'o': outline, 'p': p, 'v': 145, 'g': mark}
