"""Nagano Prefectural Art Museum, beside Zenko-ji on the slope of Joyama Park.

The main building (2021) steps down the hill: a glazed two-storey front to the park whose broad flat roof is a terrace level with the
street behind it, and on its north edge a tall wedge, sharp end to the street, with a thin canopy on leaning posts along the
terrace. A glazed bridge crosses a water court to the older Higashiyama Kaii Gallery, a long white block with a lower arm.
Architects (published): Hiroshi Miyazaki (Plants Associates) for the main building, Yoshio Taniguchi for the gallery.
Plan: OpenStreetMap, checked on the satellite picture. Measured (Nagano's PLATEAU city model, 2024): main building 14.9 m, gallery
10.6 m, link 4.4 m; the ground (state lidar) is 406 m at the park front, 410.5 m by the gallery and 415.5 m on the street, so
heights here stand on the park's level: terrace 9.8 m, gallery 15.1 m, and the walls uphill show more than they do. Off
photographs and shadows: plant block on the terrace 14.6 m, the gallery's arm 3 m lower than the rest, storey lines, canopy.
Left out: the terrace furniture, the water court and its stairs. `along` runs east (bearing 92), `out` runs south; the gallery has a
frame of its own at bearing 107.
"""


def draw(h):
    s = h.site(92, 36.6617, 138.1909)
    t = h.site(107, 36.6622, 138.1911)
    p = []

    def add(f, pts, top, base=0):
        p.append(h.part(f.ring(pts), base, top))

    # The front: the ground floor, the glazed floor set back over it, the roof that is the terrace.
    add(s, [(-65, -.6), (-22, -.6), (-22, 2.2), (20, 2.4), (19.7, 41.4), (-65, 38.6)], 4.7)
    add(s, [(-63, -.6), (-22, -.6), (-22, 2.2), (20, 2.4), (19.7, 41.4), (-54, 38.8), (-54, 28), (-63, 28)], 9, 4.7)
    add(s, [(-65.5, -3.1), (-22.4, -3.1), (-22, 2.2), (20, 2.4), (19.7, 41.4), (-54, 38.8), (-54, 28), (-65.4, 28)], 9.8, 9)
    add(s, [(-64.6, 28), (-54, 28), (-54, 38.8), (-64.6, 38.6)], 8.8, 4.7)
    # The plant block at the south edge of the terrace, the yard wing below it.
    add(s, [(-29.6, 28.8), (2.6, 29), (2.5, 37), (-29.7, 36.8)], 14.6, 9.8)
    add(s, [(-31.4, 39.8), (-1.8, 40.7), (-1.6, 49.4), (-31.4, 49.1)], 8.6)
    # The wedge, the canopy along the terrace and its leaning posts.
    add(s, [(-17.3, -17.9), (34.4, -3.2), (32.9, 2.3), (-22, 2.2), (-22.4, -3.4)], 14.9)
    add(s, [(-21.6, 2.2), (20.3, 2.4), (20.2, 8.5), (-21.6, 8.5)], 14.9, 14.1)
    for k in range(5):
        a = -18.6 + 8.9 * k
        add(s, [(a, 6), (a + .5, 6), (a + .5, 6.5), (a, 6.5)], 14.1, 9.8)
    # The bridge.
    add(s, [(8.9, -32.7), (12.5, -31.7), (6.7, -10.6), (3.2, -11.6)], 8.6, 4.8)
    # The Higashiyama Kaii Gallery: the long block, its arm, the link, the low box at the north end.
    add(t, [(4, -31), (14.8, -31), (14.8, -25.5), (27, -25.5), (26.8, 14), (13, 14), (13, -11.6), (8.5, -11.6), (8.5, -18), (4, -18)], 15.1)
    add(t, [(-18, 7.2), (13, 7.4), (13, 14), (-18, 13.8)], 11.9)
    add(t, [(-7, 13.9), (13, 14), (13, 21), (3, 21), (3, 24.6), (-7, 24.4)], 8.9)
    add(t, [(14.8, -38), (24.4, -38), (24.4, -25.5), (14.8, -25.5)], 8)
    o = [s.ring([(-65.5, -3.1), (-22.4, -3.4), (-17.3, -17.9), (34.4, -3.2), (32.9, 2.3), (20.2, 2.4), (19.7, 41.5), (-1.8, 41), (-1.6, 49.4), (-31.4, 49.1), (-31.4, 39), (-65, 38.6)]),
         t.ring([(4, -31), (14.8, -31), (14.8, -38), (24.4, -38), (24.4, -25.5), (27, -25.5), (26.8, 14), (13, 14), (13, 21), (3, 21), (3, 24.6), (-7, 24.4), (-7, 13.9), (-18, 13.8), (-18, 7.2),
                 (13, 7.4), (13, -11.6), (8.5, -11.6), (8.5, -18), (4, -18)])]
    # From the park: the wedge standing over the long roof, the glazed floor, the piers.
    mark = ['###........',
            '####.......',
            '####.......',
            '###########',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###########',
            '###..#..#..',
            '###..#..#..']
    return {'o': o, 'p': p, 'v': 112, 'g': mark}
