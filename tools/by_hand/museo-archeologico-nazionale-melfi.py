"""Museo Archeologico Nazionale del Melfese "Massimo Pallottino", Melfi: the castle of Melfi, which the museum is housed in. A ring of square and
five-sided towers and curtain walls round a four-storey palace with its own small court; a long hall closes the north-west side and a
separate tower stands below it.

`along` runs north, `out` runs east, from the record's pin. Ground = the terrace before the gate, at the foot of the south-east and south
towers (563 m above sea). The hill falls away to the north-west: seen from there the hall's wall is about 10 m taller than drawn and the
separate tower 18 m taller.

Measured: every corner and the top of every block are the Region of Basilicata's surveyed building volumes and spot levels
(rsdi.regione.basilicata.it): east tower 586.0 m above sea, court side of the palace 585.5, south tower 585.2, south-east tower 583.1, west tower
578.8, curtain walls 572.1 and 579.4, hall 575.0, separate tower 573.9.
From one aerial photograph whose camera was fitted to those levels (within about 1 m): the palace's eaves (20.3), the hall's eaves and ridge
(11.1 and 14.5; drawn a little lower to agree with the survey's 12.0 on its slope), and the low wall between the hall and the west tower.
The palace roofs fall outwards from the court, as the aerial picture shows. Estimated: the level of the yards behind the gate, about 3 m.
Left out: the bridge, the parapet walls of the terraces and the walled yard below the hall.
"""


def draw(h):
    s = h.site(0, 40.99834, 15.652864)
    part = h.part
    def flat(pts, top, base=0):
        return part(s.ring(pts), base, top)
    e, r = 20.2, 22.4                                                    # the palace: eaves, and its roofs' upper edge round the court
    S, E, N, W = (-27.7, 8.9), (1.5, 23.7), (12.8, -2.5), (-5.6, -15.1)  # its outer corners
    cs, ce, cn, cw = (-15, 4.5), (-1.4, 11.8), (5.1, .7), (-7, -7.6)     # its court's corners
    w0, w1 = (-22.2, .7), (-12, -20.8)                                   # the west wing's outer wall
    p = [
        # yards inside the walls
        flat([(1, -27.5), (1.8, -28.6), (22.4, -11.8), (11.8, -3.5), (2.9, -7.9), (-6.5, -15.4), (-6.5, -17.6)], 2.8),
        flat([(-27.7, 8.9), (1.5, 23.7), (17.7, 31.3), (7.5, 39.5), (4.3, 41), (-1.4, 39.8), (-7, 37.8), (-13.7, 33.7), (-27.8, 24.6), (-31, 21.1), (-31.7, 16.7), (-29.7, 17.6)], 3),
        flat([(13.3, -1.7), (22, 2), (20.9, 19.2), (23.4, 24.6), (6.9, 16.2), (5.8, 15.6)], 3.7),
        # the palace
        flat([S, E, (6.9, 16.2), (14.2, 1.7), N, W, (-6.5, -17.6), w1, w0, (-25.1, -1.2)], e),
        s.slope([S, E], [(-25.1, -.9), ce], e, r),
        s.slope([E, N], [ce, cn], e, r),
        s.slope([N, W], [cn, cw], e, r),
        s.slope([w1, w0], [(-4.9, -11), cs], e, r),
        flat([(-11, -1.5), (-4.5, 2.6), (-4.1, 1.9), (.4, 4.4), (-3.8, 10.5), cs], r, e),
        # the south tower and the block that joins it to the palace
        flat([(-33, -3.7), (-31, 7), (-31.7, 16.7), (-34.6, 16.5), (-36.5, 17.3), (-42, 17.7), (-44.8, 13.3), (-43.5, 7.6), (-35.3, 5.9)], 22.2),
        flat([(-33, -3.7), (-29.8, -2.7), (-28.1, -5.8), (-24.3, -4.2), (-25.1, -1.2), S, (-29.7, 17.6), (-31.7, 16.7), (-31, 7)], e),
        # the south-east curtain with its small tower, the tower beside the gate, the east curtain with its small tower
        flat([(-31.7, 16.7), (-31, 21.1), (-27.8, 24.6), (-13.7, 33.7), (-7, 37.8), (-7.5, 40.4), (-12.9, 36.8), (-20.3, 31.9), (-25.9, 28.3), (-29.3, 26.2), (-36.5, 17.3), (-34.6, 16.5)], 9.1),
        flat([(-20.3, 31.9), (-24.5, 37.1), (-29.2, 32.7), (-25.9, 28.3)], 9.1),
        flat([(-7.5, 40.4), (3.2, 42.3), (2.5, 50), (-2.8, 52.7), (-8, 49.3)], 20.1),
        flat([(-7.5, 40.4), (-7, 37.8), (-1.4, 39.8), (4.3, 41), (7.5, 39.5), (17.7, 31.3), (19.7, 29.4), (21.3, 29.3), (17.4, 33.9), (8.6, 41), (3.2, 42.3)], 16.4),
        flat([(21.3, 29.3), (25.9, 34.9), (21.1, 38.7), (17.4, 33.9)], 16.4),
        # the blocks along the east and north sides, with the tallest tower
        flat([(6.9, 16.2), (23.4, 24.6), (25.5, 25.3), (21.3, 29.3), (19.7, 29.4), (17.7, 31.3), (1.5, 23.7)], 14.3),
        flat([(26.3, 11.6), (31.5, 18.7), (25.5, 25.3), (23.4, 24.6), (24.7, 23.4), (20.9, 19.2), (24.2, 12.8)], 10.4),
        flat([(25.8, 2.2), (30.6, 7.2), (26.3, 11.6), (24.2, 12.8), (19.1, 7.6), (20.2, 6.7)], 23),
        flat([(25.3, -1.7), (28.7, 1.5), (25.8, 2.2), (20.2, 6.7), (13.4, 3.4), (14.2, 1.7), (17.2, 2.9), (23, -3.8)], 17.4),
        flat([(22.4, -11.8), (23.2, -12.5), (29.2, -6), (25.3, -1.7), (23, -3.8), (17.2, 2.9), (14.2, 1.7), (11.7, .8), (13.3, -1.7), (11.8, -3.5)], 13.5),
        flat([(29.2, -6), (30.7, -4.4), (33, -2), (28.7, 1.5), (25.3, -1.7)], 10.3),
        flat([(30.7, -4.4), (36.9, -12.4), (39, -10.6), (33, -2)], 15.4),
        # the long hall and the two blocks at its north end
        flat([(9.3, -36.2), (36.3, -12.9), (30, -5.2), (1.8, -28.6)], 10.8),
        part(s.ring([(9.3, -36.2), (36.3, -12.9), (30, -5.2), (1.8, -28.6)]), 10.8, 14, 3.2, 'gabled'),
        flat([(34.5, -14.4), (39.3, -20.8), (41.9, -18.7), (41.3, -17.6), (42.9, -16.3), (39, -10.6), (36.9, -12.4)], 9),
        flat([(41.9, -18.7), (43.6, -21.4), (47.7, -18.1), (44.7, -14.8), (41.3, -17.6)], 9.7),
        # the wall to the west tower, the tower (open inside), and the curtain on to the south tower
        flat([(1, -27.5), (2.8, -30.2), (-15.3, -35.2), (-16, -33.2)], 8.6),
        flat([(-19.5, -30.8), (-20.3, -28.5), (-29.4, -32.8), (-28.7, -40.2), (-22.1, -43.1), (-13.8, -38), (-15.3, -35.2), (-20.3, -28.5),
              (-19.5, -30.8), (-16.8, -36.5), (-22.5, -40), (-26.5, -38.1), (-27, -33.7)], 15.8),
        flat([(-15.3, -35.2), (-16, -33.2), (-30.2, -9.3), (-32.3, -8.1), (-29.1, -13.8), (-20.3, -28.5)], 15.8),
        flat([(-32.3, -8.1), (-38, -11.1), (-35.4, -16.8), (-29.1, -13.8)], 15.8),
        flat([(-33, -3.7), (-32.3, -8.1), (-30.2, -9.3), (-28.6, -8.4), (-29.8, -6.7), (-28.1, -5.8), (-29.8, -2.7)], 15.8),
        # the separate tower below the hall, and the wall that leads to it
        flat([(18.3, -46.9), (14.9, -47.4), (15.5, -54.9), (23.8, -53.9), (23.2, -46.1)], 10.9),
        flat([(14.9, -47.4), (18.3, -46.9), (15.2, -42), (9.8, -35.7), (8.1, -36.5)], 3.2),
    ]
    o = [(-44.8, 13.3), (-43.5, 7.6), (-35.3, 5.9), (-32.3, -8.1), (-38, -11.1), (-35.4, -16.8), (-29.1, -13.8), (-20.3, -28.5), (-29.4, -32.8), (-28.7, -40.2),
         (-22.1, -43.1), (-13.8, -38), (-15.3, -35.2), (2.8, -30.2), (8.1, -36.5), (14.9, -47.4), (15.5, -54.9), (23.8, -53.9), (23.2, -46.1), (18.3, -46.9),
         (15.2, -42), (9.8, -35.7), (34.5, -14.4), (39.3, -20.8), (41.9, -18.7), (43.6, -21.4), (47.7, -18.1), (44.7, -14.8), (42.9, -16.3), (33, -2),
         (28.7, 1.5), (30.6, 7.2), (26.3, 11.6), (31.5, 18.7), (25.5, 25.3), (21.3, 29.3), (25.9, 34.9), (21.1, 38.7), (17.4, 33.9), (8.6, 41),
         (3.2, 42.3), (2.5, 50), (-2.8, 52.7), (-8, 49.3), (-7.5, 40.4), (-20.3, 31.9), (-24.5, 37.1), (-29.2, 32.7), (-25.9, 28.3), (-29.3, 26.2), (-36.5, 17.3), (-42, 17.7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 305, 'g': [
        '.........#.',
        '.#......###',
        '###.###.###',
        '###########',
        '###########',
        '###########',
        '###########',
        '####...####',
        '####.#.####',
        '####.#.####',
        '####.#.####']}
