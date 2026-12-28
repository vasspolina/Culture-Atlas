"""Pranas Domsaitis Gallery, Liepu g. 29-35, Klaipeda: four old street houses joined to modern flat-roofed halls behind
(Zigmas Rutkauskas; opened 1973, enlarged 1978: krastogidas.lt).

From left to right on the street: the white gabled no. 29; the two-storey cream no. 31 and the green entrance link, one
flat range; the cream villa no. 33 with its shaped gable; the red-brick no. 35 with steep tiled roofs crossing.
Sources: OpenStreetMap (ways 323031030, 323031031 and 323031032); Esri's aerial for the roofs and the halls; four
photographs of the street front (bilietai.lt, biblioteka.lt twice, krastogidas.lt). OpenStreetMap is changed in two
places: the brick house stands about 2.5 m behind its outline's front line in the aerial and the photographs, and the
rear west wing is 10 m deep in the aerial, not 13.
Heights: no open survey of Lithuania gives them, so the front was solved from the four photographs together, on the
plan's ends, above the pavement: range 8.9, villa 10.5 and its gable 12.7, no. 29 eaves 7.5 and ridge 13.5, its cross
gable 12.8, brick house eaves 6.4 and ridge 11.2, its low wing 5.6 and 8.5. Error about 0.8 m.
Estimated, from the lean and shadows in the aerial alone: the halls behind (9.5, 10.5, 7.5 and 3.5) and the low annexes.
No photograph shows them. Left out: the brick roof's clipped gable tops, the balustrade, the entrance steps.

`along` runs west-south-west with the street (bearing 238.7) from the record's pin; `out` runs away from the street.
"""


def draw(h):
    s = h.site(238.7, 55.7146, 21.1402)
    P = lambda pts, b, t: h.part(s.ring(pts), b, t)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    R = lambda a0, a1, o0, o1, b, t, across=0: [[s.box(a0, a1, o0, o1)], b, t, t - b, 'gabled', None, across]
    main = [(2, -13.7), (38.6, -13.7), (38.6, -3.5), (30.7, -3.5), (30.7, 16), (54.9, 16), (54.9, 26), (30, 26), (30, 37.4),
            (17.1, 37.4), (17.1, 2.5), (15.4, 2.4), (15.4, -6.7), (11.4, -6.7), (11.4, 5.1), (4.8, 5.1), (4.8, 8.1), (2, 8.1)]
    brick = [(2, -10.2), (2, 3.2), (-2.2, 3.2), (-2.2, 6.7), (-6.2, 6.7), (-6.2, 3.6), (-9.6, 3.6), (-9.6, -0.7), (-11.5, -0.7),
             (-11.5, -8.6), (-9.6, -8.6), (-9.6, -11.2), (-2.9, -11.2), (-2.9, -10.2)]
    p = [
        # no. 31 and the entrance link
        P([(10.3, -13.7), (38.6, -13.7), (38.6, -3.5), (15.4, -3.5), (15.4, -6.7), (10.3, -6.7)], 0, 8.9),
        # no. 33, the villa, with its shaped gable
        P([(2, -13.7), (10.3, -13.7), (10.3, -6.7), (11.4, -6.7), (11.4, 5.1), (2, 5.1)], 0, 10.5),
        B(2.4, 6.4, -13.7, -13.1, 10.5, 11.5),
        B(3.7, 5.2, -13.7, -13.1, 11.5, 12.7),
        B(2, 4.8, 5.1, 8.1, 0, 3.5),
        # the halls behind
        P([(15.4, -7.5), (30.7, -7.5), (30.7, 16), (23, 16), (23, 23.5), (17.1, 23.5), (17.1, 2.5), (15.4, 2.5)], 0, 9.5),
        B(23, 42.5, 16, 26, 0, 10.5),
        B(42.5, 54.9, 16, 26, 0, 3.5),
        P([(17.1, 23.5), (23, 23.5), (23, 26), (30, 26), (30, 37.4), (17.1, 37.4)], 0, 7.5),
        # no. 29
        B(38.6, 57.4, -13.7, -3.5, 0, 7.5),
        R(38.6, 57.7, -14, -3.2, 7.4, 13.5),
        B(40.4, 51.2, -13.7, -9.5, 7.4, 9.8),
        R(42.4, 49.2, -13.9, -8.6, 9.7, 12.8, 1),
        # no. 35, the brick house
        B(-9.6, -2.9, -11.2, 3.6, 0, 6.4),
        R(-10.2, -2.3, -12, 4.2, 6.2, 11.2),
        B(-11.5, -9.6, -8.6, -0.7, 0, 6.4),
        R(-12.1, -6.2, -9.1, -0.2, 6.2, 11, 1),
        B(-2.9, 2, -10.2, 3.2, 0, 5.6),
        R(-6.2, 2, -10.6, 3.6, 5.5, 8.5, 1),
        B(-6.2, -2.2, 3.6, 6.7, 0, 3.5)]
    return {'o': [s.ring(main), s.box(38.6, 57.4, -13.7, -3.5), s.ring(brick)], 'p': p, 'v': 312, 'g': [
        '.....#.....',
        '....###....',
        '..#####..#.',
        '..#####.###',
        '###########',
        '#.##.#.####',
        '######.#.#.',
        '#.##.#.####',
        '#..#######.',
        '#..#######.']}
