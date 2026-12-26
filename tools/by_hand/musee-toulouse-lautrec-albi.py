"""Musée Toulouse-Lautrec, Albi: the Palais de la Berbie, the brick fortress of the bishops of Albi (13th century, the
keep called the Tour Saint-Michel among the oldest parts), turned into a residence in the 15th to 17th centuries and a
museum since 1922.

Sources: the outline and court mapped in OpenStreetMap (relation 3243408, one flat block); wall lines inside it and all
heights measured in the national laser survey of France (IGN LiDAR HD, surface model at 0.5 m) above the street and the
court (165 m); photographs on Wikimedia Commons of the entrance side from the place Sainte-Cécile, the court, the garden
front from the west and the palace from across the Tarn.
Measured: the keep 35.5 m at its walls and 38 m at the ridge; the Sainte-Catherine block 17 to 22 m; the ranges round
the court 14 to 16 m to the eaves and 17 to 21 m to the ridges; the chapel 24.5 and 27 m; the curtain on the street 11 to
12 m, the outer range 14 m, the round tower at its end 5 m. Estimated: the peaks of the chapel's gable and its two
pointed turrets and of the stair turrets, which the survey barely catches (from the photographs), and the small pavilion roof.
The garden front goes down another 10 m below the court to the parterre; the map is flat, so that depth is not shown.
The gardens, the river ramparts, the tourist office at the gate and the canons' houses on the south-west are left out.

`along` runs a little south of east (bearing 97) from the keep toward the street; `out` runs south to the cathedral.
"""


def draw(h):
    s = h.site(97)
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def drum(a, o, r, top, roof=0, shape='', base=0):
        p.append(h.part(s.circle(a, o, r, 20), base, top, roof, shape))

    # The keep, its round towers and the thick spur wall at its south-east corner.
    box(-39.8, -19.6, 0.8, 15.4, 38.0, 2.6, 'hipped')
    drum(-41.0, 4.4, 3.6, 35.8, 0.8, 'cone')
    drum(-20.0, 3.2, 4.2, 35.8, 0.8, 'cone')
    p.append(h.part(s.ring([(-22.4, 14.0), (-18.8, 14.0), (-17.2, 20.6), (-20.6, 21.4)]), 0, 35.0))
    # The Sainte-Catherine block on the garden: one roof falling to the north between two round towers.
    q = h.part(s.box(-41.8, -19.5, -12.8, 0.8), 0, 22.0, 4.6, 'skillion')
    q[5] = 7
    p.append(q)
    drum(-41.9, -10.8, 3.9, 18.2, 1.0, 'cone')
    drum(-21.4, -11.4, 4.0, 18.2, 1.0, 'cone')
    # The north range of the court: its tall west part, then the range with the steep slate roof.
    box(-19.8, -6.3, -9.0, 3.0, 23.0, 0.8, 'gabled')
    box(-6.3, -1.0, -9.0, 3.2, 18.0, 1.0, 'gabled')
    box(-1.0, 25.0, -8.2, 3.0, 21.0, 6.0, 'gabled')
    # The gallery along the garden, and the corner pavilion with its pointed stair turret.
    box(-17.4, 15.0, -13.2, -8.2, 6.0)
    box(15.0, 25.0, -14.2, -7.0, 16.0, 2.2, 'hipped')
    drum(27.4, -10.8, 3.0, 26.0, 9.0, 'cone')
    # The Amboise range on the street, its steep roof, and the lower part toward the court.
    box(19.5, 29.6, -8, 18.0, 21.0, 5.5, 'gabled')
    box(14.4, 19.5, 2.4, 17.2, 15.3)
    # The south range of the court.
    box(-17.4, 4.2, 15.8, 22.0, 17.2, 1.4, 'gabled')
    box(4.2, 12.6, 16.6, 27.0, 18.2, 2.2, 'gabled')
    # The chapel: ridge to the street, the tall gable with its two turrets at the east end.
    box(12.6, 27.6, 17.4, 27.2, 27.2, 2.7, 'gabled')
    q = h.part(s.box(24.6, 27.9, 18.6, 26.0), 0, 31.5, 6.0, 'gabled')
    p.append(q)
    q[6] = 0
    drum(25.8, 18.2, 1.5, 31.5, 4.0, 'cone', 18)
    drum(25.8, 26.6, 1.5, 31.5, 4.0, 'cone', 18)
    # The curtain wall on the street, running north to the outer range and its round tower above the river.
    p.append(h.part(s.ring([(26.4, -13.6), (29.9, -12.8), (36.8, -35.2), (32.2, -35.0)]), 0, 11.5, 2.0, 'gabled'))
    p.append(h.part(s.ring([(15.4, -51.0), (23.4, -48.2), (34.4, -45.0), (32.6, -37.4), (12.3, -43.4)]), 0, 14.0, 3.5, 'gabled'))
    drum(35.0, -40.2, 4.7, 13.0, 3.0, 'cone')
    drum(10.9, -50.0, 4.5, 5.0)

    outline = s.ring([(-17.0, -13.2), (15.0, -13.2), (15.2, -14.2), (26.2, -14.4), (32.2, -34.4), (12.1, -43.2), (12.5, -45.8),
                      (8.8, -46.0), (6.5, -50.5), (8.4, -53.4), (11.5, -54.3), (15.3, -50.8), (23.4, -48.2), (34.0, -45.0),
                      (39.4, -41.2), (38.0, -35.7), (36.7, -35.2), (30.1, -12.1), (27.9, 27.2), (4.2, 27.0), (4.2, 22.0),
                      (-17.4, 21.0), (-20.6, 21.4), (-22.4, 15.4), (-39.8, 15.4), (-44.2, 4.8), (-42.0, 1.0), (-42.0, -7.0),
                      (-45.8, -10.8), (-42.9, -14.5), (-37.7, -13.0), (-25.3, -13.0), (-21.4, -15.5)])
    # Its mark: from the place Sainte-Cecile, the keep with its round towers on the left, the gabled chapel on the right.
    mark = ['###........',
            '####.....#.',
            '####....###',
            '#.##.######',
            '####.######',
            '#.##.#.#.##',
            '####.#.#.##',
            '###########',
            '###########',
            '#####.#####',
            '#####.#####']
    # From the south-east, by the cathedral square.
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
