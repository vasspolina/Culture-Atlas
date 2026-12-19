"""High Museum of Art, 1280 Peachtree Street, Atlanta (Richard Meier, 1983, now the Stent Family Wing; three buildings
by Renzo Piano, 2005: the Wieland Pavilion, the Anne Cox Chambers Wing and an administrative centre).

OpenStreetMap outlines the whole museum and each building well (way 28961738 and its parts) but stands them all at
12.8 to 16 m, flat, so Meier's atrium did not show. Here every ring is OpenStreetMap's, in metres in the frame below;
the heights and the atrium are drawn from Meier's published plans, roof plan and sections (ArchDaily, "AD Classics: High
Museum of Art"), the view from the lawn at Peachtree and 16th Street (Wikimedia Commons, "High Museum in Atlanta.jpg"),
the evening view down the ramp, and the piazza views of the Piano buildings (RPBW project page). Meier's building is a
near square, 46 m a side, three quadrants of galleries round a quarter-round, top-lit atrium that faces Peachtree
Street, with a long ramp running down to the street; the atrium's centre (74, -25) and radius (24 m) are the circle that
OpenStreetMap's curved wall fits. Published: the plan, the 36.6 by 24.4 m gallery floors of the Wieland Pavilion, the
roof of light scoops. Estimated from the photographs and sections: every height (Meier galleries 24 m, atrium wall
21 m stepping up to its skylight at 25 m, Wieland Pavilion 22.5 m plus its scoops, the other Piano buildings 18 m,
Hill Auditorium 11 m). `along` runs from the pin east-north-east, square to Peachtree Street (the street is at
along = 150); `out` runs south-south-east, from 16th Street towards 15th.
"""


def draw(h):
    s = h.site(61, 33.78955, -84.38627)
    part = h.part
    OUTLINE = [(-35.2, 83.6), (-33.4, 77.9), (-20.3, 37.9), (-19.9, 36.8), (-19.4, 35.2), (-17.2, 28.6),
        (-13.6, 17.4), (-10, 6.6), (-8.2, 6.5), (-8.2, 4.3), (-8.3, 2.8), (-8.3, 1.3), (-7.3, -1.7), (-1.1, -21.1),
        (4.6, -21.2), (4.7, -23.9), (4.9, -26.2), (0.5, -26.3), (7.7, -48.8), (10, -48.8), (10, -51.8),
        (40.3, -51.8), (40.3, -34.4), (42.2, -34.4), (42.2, -26), (47.2, -26.1), (48.7, -26.1), (48.7, -31.1),
        (59.2, -31), (59.2, -32.6), (55.2, -32.6), (55.4, -46.6), (69.3, -46.7), (69.3, -43.1), (74.5, -43.1),
        (74.5, -46.7), (101.6, -46.8), (101.7, -26.3), (103.6, -26.3), (104.7, -26), (105.5, -25.2), (107, -19.7),
        (108.3, -18.4), (108.7, -17.7), (109, -17), (109.1, -16.2), (109.1, -15.4), (108.8, -14), (108, -12.8),
        (107.1, -12), (106.4, -11.6), (105.2, -11), (104.5, -11.4), (101.1, -11), (100.9, -12.6), (99.4, -12.7),
        (99.3, -18), (96.3, -18.8), (95.1, -15.9), (93.2, -12.9), (91.3, -10.8), (89.8, -9.5), (88.2, -8.4),
        (84.4, -6.4), (85.8, -3.7), (88, -4.8), (90.2, -6.3), (92.1, -7.8), (93.9, -5.3), (95.8, -6.7), (102.3, 4.6),
        (102.8, 4.3), (103.5, 3.9), (105.1, 6.7), (102.3, 8.4), (103, 9.5), (101.6, 11.9), (93.2, 16.7),
        (91.4, 13.5), (91, 13.8), (90.6, 14), (85.8, 5.8), (80.1, 7.2), (79.7, 5.4), (75.8, 5.6), (75.4, 5.2),
        (75.5, 1.3), (75.5, -1.1), (54.8, -0.6), (55.3, -21.9), (53.9, -21.9), (50.1, -21.9), (46.5, -21.8),
        (46.5, -15.3), (48.5, -15.3), (48.7, -4.3), (48.6, 7.4), (37.1, 7.3), (37.1, -1.4), (18, -1.5), (9.6, -1.5),
        (9.6, -7), (6.2, -7), (6.2, -1.6), (6.1, 1.5), (6.1, 3.1), (6.1, 4.8), (6.1, 11.2), (6, 28.5), (6, 34.7),
        (6, 36.6), (6, 37.8), (6, 44.5), (3.1, 44.5), (-7.1, 44.6), (-7.1, 49.6), (-7.2, 52), (-7.5, 76.2),
        (-7.5, 78.6), (-7.6, 83.9), (-17.7, 83.8), (-17.6, 77.9), (-20.6, 77.9), (-20.7, 83.7), (-25.3, 83.7),
        (-28, 83.7)]
    WIELAND = [(6.2, -1.6), (-7.3, -1.7), (-1.1, -21.1), (4.6, -21.2), (4.7, -23.9), (4.9, -26.2), (0.5, -26.3),
        (7.7, -48.8), (10, -48.8), (10, -51.8), (40.3, -51.8), (40.3, -34.4), (42.2, -34.4), (42.2, -26),
        (42.2, -21.8), (46.5, -21.8), (46.5, -15.3), (48.5, -15.3), (48.7, -4.3), (48.6, 7.4), (37.1, 7.3),
        (37.1, -1.4), (18, -1.5), (9.6, -1.5), (9.6, -7), (6.2, -7)]
    CHAMBERS = [(-8.3, 2.8), (6.1, 3.1), (6.1, 4.8), (6.1, 11.2), (6, 28.5), (6, 34.7), (-19.4, 35.2), (-17.2, 28.6),
        (-13.6, 17.4), (-10, 6.6), (-8.2, 6.5), (-8.2, 4.3)]
    BUNZL = [(-20.3, 37.9), (6, 37.8), (6, 44.5), (3.1, 44.5), (-7.1, 44.6), (-7.1, 49.6), (-7.2, 52), (-7.5, 76.2),
        (-7.5, 78.6), (-7.6, 83.9), (-17.7, 83.8), (-17.6, 77.9), (-20.6, 77.9), (-20.7, 83.7), (-25.3, 83.7),
        (-28, 83.7), (-35.2, 83.6), (-33.4, 77.9)]
    LINK_N = [(-8.3, 2.8), (-8.3, 1.3), (-7.3, -1.7), (6.2, -1.6), (6.1, 1.5), (6.1, 3.1)]
    LINK_S = [(-20.3, 37.9), (-19.9, 36.8), (-19.4, 35.2), (6, 34.7), (6, 36.6), (6, 37.8)]
    HILL = [(90.6, 14), (85.8, 5.8), (80.1, 7.2), (79.7, 5.4), (75.8, 5.6), (75.4, 5.2), (75.5, 1.3), (75.5, -1.1),
        (78.9, -1.5), (81.3, -2), (83.6, -2.7), (85.8, -3.7), (88, -4.8), (90.2, -6.3), (92.1, -7.8), (93.9, -5.3),
        (95.8, -6.7), (102.3, 4.6), (102.8, 4.3), (103.5, 3.9), (105.1, 6.7), (102.3, 8.4), (103, 9.5),
        (101.6, 11.9), (93.2, 16.7), (91.4, 13.5), (91, 13.8)]
    MEIER = [(48.7, -26.1), (48.7, -31.1), (59.2, -31), (59.2, -32.6), (55.2, -32.6), (55.4, -46.6), (69.3, -46.7),
        (69.3, -43.1), (74.5, -43.1), (74.5, -46.7), (101.6, -46.8), (101.7, -26.3), (103.6, -26.3), (104.7, -26),
        (105.5, -25.2), (107, -19.7), (108.3, -18.4), (108.7, -17.7), (109, -17), (109.1, -16.2), (109.1, -15.4),
        (108.8, -14), (108, -12.8), (107.1, -12), (106.4, -11.6), (105.2, -11), (104.5, -11.4), (101.1, -11),
        (100.9, -12.6), (99.4, -12.7), (99.3, -18), (96.3, -18.8), (95.1, -15.9), (93.2, -12.9), (91.3, -10.8),
        (89.8, -9.5), (88.2, -8.4), (84.4, -6.4), (85.8, -3.7), (83.6, -2.7), (81.3, -2), (78.9, -1.5), (75.5, -1.1),
        (54.8, -0.6), (55.3, -21.9), (55.2, -26.2)]
    BRIDGE = [(47.2, -26.1), (48.7, -26.1), (55.2, -26.2), (55.3, -21.9), (53.9, -21.9), (50.1, -21.9),
        (46.5, -21.8), (42.2, -21.8), (42.2, -26)]

    p = []
    # Meier's building: a low base on its whole ring (the wavy two-storey form on the east side, the links to the
    # west), the three gallery quadrants as an L to 24 m, and the stair tower beside the atrium.
    p.append(part(s.ring(MEIER), 0, 12.0))
    p.append(part(s.ring([(55.4, -46.7), (101.6, -46.7), (101.6, -25), (74, -25), (74, -0.6), (54.8, -0.6)]), 0, 24.0))
    p.append(part(s.box(97, 101.6, -25, -18.5), 0, 22.5))
    # The atrium: a quarter round facing Peachtree Street, its glass wall to 21 m, its fan of skylights stepping up to
    # the centre.
    ca, co = 74.0, -25.0
    p.append(part(s.arc(ca, co, 0.01, 23.5, 0, 90), 0, 21.0))
    p.append(part(s.arc(ca, co, 0.01, 17.0, 0, 90), 21.0, 23.0))
    p.append(part(s.arc(ca, co, 0.01, 9.5, 0, 90), 23.0, 25.0))
    # Hill Auditorium, the low wedge under the ramp's head, and the glass bridge across to the Wieland Pavilion.
    p.append(part(s.ring(HILL), 0, 11.0))
    p.append(part(s.ring(BRIDGE), 8.0, 14.0))
    # The ramp, from the atrium down to Peachtree Street: a walled strip in three pieces, lower towards the street.
    (a0, o0), (a1, o1), w = (93.2, -12.9), (138.4, 21.5), 4.4
    da, do = a1 - a0, o1 - o0
    n = (da * da + do * do) ** 0.5
    na, no = -do / n * w / 2, da / n * w / 2
    for i, top in enumerate((3.0, 2.2, 1.4)):
        f0, f1 = i / 3, (i + 1) / 3
        pa, po, qa, qo = a0 + da * f0, o0 + do * f0, a0 + da * f1, o0 + do * f1
        p.append(part(s.ring([(pa + na, po + no), (qa + na, qo + no), (qa - na, qo - no), (pa - na, po - no)]), 0, top))
    # Piano's Wieland Pavilion: a tall white box under its roof of light scoops, a taller core on the piazza side.
    p.append(part(s.ring(WIELAND), 0, 22.5))
    p.append(part(s.box(9.6, 40.3, -50.8, -2.5), 22.5, 24.0))
    p.append(part(s.box(37.1, 48.6, -4.3, 7.3), 0, 25.5))
    # The Anne Cox Chambers Wing, with scoops on its roof, the administrative centre, and the glass roofs between.
    p.append(part(s.ring(CHAMBERS), 0, 18.0))
    p.append(part(s.ring([(-7, 4.5), (5, 4.5), (5, 33.5), (-16.5, 33.5)]), 18.0, 19.5))
    p.append(part(s.ring(BUNZL), 0, 18.0))
    p.append(part(s.ring(LINK_N), 0, 7.0))
    p.append(part(s.ring(LINK_S), 0, 7.0))
    # Its mark: Meier's quarter-round atrium in its banded glass, the gallery block behind, the ramp down to the street.
    mark = ['....#######',
            '..###.....#',
            '.#.#.#....#',
            '#.#.#.#...#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '.......##..',
            '........##.',
            '.........##']
    # Seen from Peachtree Street, looking west-north-west up the ramp into the atrium's curve.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 286, 'g': mark}
