"""Rijksakademie van beeldende kunsten, Sarphatistraat 470, Amsterdam: the former Kavallerie-Kazerne (cavalry
barracks, Ministry of War, 1864 to 1865; riding hall 1874), converted for the academy by Koen van Velsen, 1991 to 1992.

The barracks is a closed quadrangle of four wings around a court. The front wing on the Sarphatistraat is the tallest,
two storeys and an attic under a hipped roof, with a middle risalit under a pediment over the gateway (keystone 1864).
The other three wings are lower, under hipped roofs. East of it stands the riding hall under a long gable roof, joined
by a corridor. Van Velsen filled the court with a block of studios and workshops of several flat-roofed heights and
a square tower, added sawtooth-roofed studios behind the riding hall, and a low canteen on the Singelgracht.

Sources: the Rijksmonumentenregister entry (monument 518468) for the plan, storeys, roofs and dates; the PDOK aerial
photograph (Actueel_orthoHR) for the roofs, the court building and the sawtooth studios; the 3D BAG model of the
building (BAG pand 0363100012165748, LoD 2.2, from the AHN5 laser survey of 2023) for the outline and every height.
Measured there, above the ground: front wing eaves 11.0 m, ridge 17.4 m; the three other wings eaves 8.1 m, ridge
10.6 m; the pediment 13.3 m; riding hall eaves 6.8 m, ridge 12.3 m; court building roofs 12.8, 13.7, 14.2 and 15.3 m,
its tower 19.3 m, a stair head 18.8 m; sawtooth studios 13.6 m and 8.5 m at their peaks; canteen 5.9 m. The outline
is the BAG footprint (it matches the OpenStreetMap outline, relation 3604224, within half a metre), simplified to
0.35 m. Estimated: the sawtooth rows are drawn as equal strips, five and four of them, as the aerial photograph shows.

`along` runs east-north-east along the Sarphatistraat front from its west corner; `out` runs south-south-east, from
the street front across the court towards the Singelgracht. The front wing lies between out = 0 and 13.2, the court
between along 12.8 and 72.7, the riding hall between along 91.4 and 112.
"""


def draw(h):
    s = h.site(71.46, 52.362825, 4.917184)
    part = h.part
    # The ground the building covers, with its four open courts.
    outline = [s.ring(r) for r in (
        [(35.9, 63.0), (34.9, 69.3), (20.9, 67.0), (22.0, 60.7), (30.6, 62.1), (31.7, 56.2), (-0.1, 56.3),
         (0.0, 0.0), (35.3, 0.1), (35.3, -0.5), (50.3, -0.5), (50.3, 0.1), (85.6, 0.0), (85.4, 26.8),
         (91.4, 26.8), (91.3, -6.2), (112.1, -6.2), (112.0, 35.6), (105.0, 35.6), (105.0, 36.8), (112.9, 38.2),
         (111.3, 47.6), (101.5, 46.0), (101.9, 41.7), (85.4, 39.2), (85.4, 41.3), (86.6, 42.3), (87.2, 41.6),
         (89.5, 42.0), (89.6, 41.5), (98.5, 43.0), (96.6, 54.3), (87.7, 52.8), (88.3, 49.2), (88.9, 48.5),
         (88.5, 48.4), (89.3, 43.5), (85.4, 42.9), (85.5, 56.3), (33.4, 56.2), (32.4, 62.4)],
        [(35.4, 37.4), (33.1, 37.0), (32.6, 39.8), (29.9, 39.4), (30.4, 36.4), (16.1, 34.1), (15.6, 35.4),
         (12.8, 34.7), (12.8, 43.4), (34.1, 43.4)],
        [(99.9, 35.5), (91.4, 35.6), (91.4, 29.8), (85.4, 29.8), (85.4, 37.1), (99.5, 39.2)],
        [(38.9, 27.2), (47.5, 28.5), (50.0, 13.0), (12.8, 13.0), (12.8, 31.2), (16.5, 21.9), (21.7, 22.8),
         (21.5, 23.8)],
        [(50.6, 39.7), (36.7, 37.6), (35.6, 43.4), (72.8, 43.5), (72.7, 35.2), (72.7, 13.0), (51.4, 13.0),
         (50.7, 16.6), (59.1, 18.0), (57.5, 27.8), (50.1, 26.6), (49.7, 29.0), (51.6, 29.3), (50.5, 34.3),
         (53.1, 34.4), (51.7, 36.0), (50.2, 35.9), (50.1, 36.6), (51.1, 36.8)])]
    p = []
    # The barracks. The front wing on the Sarphatistraat: eaves 11.0 m, hipped roof to 17.4 m.
    p.append(part(s.box(0, 85.4, 0, 13.2), 0, 17.4, 6.4, 'hipped'))
    # The middle risalit and its pediment, the ridge running back from the street.
    p.append([[s.box(35.3, 50.3, -0.5, 4.0)], 0, 13.3, 2.3, 'gabled', None, 1])
    # The west, east and south wings: eaves 8.1 m, hipped roofs to 10.6 m (the side wings run up into the front wing).
    p.append(part(s.box(0, 12.8, 6.6, 56.3), 0, 10.6, 2.5, 'hipped'))
    p.append(part(s.box(72.7, 85.4, 6.6, 56.3), 0, 10.6, 2.5, 'hipped'))
    p.append(part(s.box(0, 85.4, 43.4, 56.3), 0, 10.6, 2.5, 'hipped'))
    # The riding hall of 1874: eaves 6.8 m, gable roof to 12.3 m, its ridge running north-south.
    p.append(part(s.box(91.4, 112.0, -6.2, 35.6), 0, 12.3, 5.5, 'gabled'))
    p.append(part(s.ring([(102.0, 35.6), (112.0, 35.6), (112.9, 38.2), (103.1, 37.6)]), 0, 7.2))
    # The corridors between the barracks, the riding hall and the studios.
    p.append(part(s.box(85.4, 91.4, 26.8, 35.5), 0, 5.2))
    p.append(part(s.ring([(85.6, 37.2), (103.4, 36.9), (101.8, 41.6), (85.6, 39.3)]), 0, 6.6))
    p.append(part(s.ring([(86.0, 41.5), (90.7, 41.7), (90.3, 43.2), (86.0, 43.0)]), 0, 8.0))

    # Van Velsen's sawtooth studios behind the riding hall, each row falling to the south-south-east.
    def sawtooth(nw, ne, se, sw, rows, top, rise):
        for i in range(rows):
            t0, t1 = i / rows, (i + 1) / rows
            a = [(w[0] + (e[0] - w[0]) * t, w[1] + (e[1] - w[1]) * t) for w, e in ((nw, sw), (ne, se)) for t in (t0, t1)]
            p.append([[s.ring([a[0], a[2], a[3], a[1]])], 0, top, rise, 'skillion', 161, 0])
    sawtooth((90.5, 42.3), (98.4, 43.6), (96.4, 54.4), (88.0, 53.0), 5, 13.6, 1.5)
    sawtooth((103.1, 37.6), (112.9, 38.2), (111.3, 47.6), (101.5, 46.0), 4, 8.5, 1.5)

    # Van Velsen's building in the court, flat roofs at four heights, with its square tower.
    p.append(part(s.ring([(16.5, 21.9), (22.8, 24.0), (20.6, 33.1), (18.9, 34.6), (15.6, 35.4), (11.2, 34.9)]), 0, 15.3))
    p.append(part(s.ring([(22.8, 24.0), (33.5, 26.4), (34.0, 37.2), (30.7, 35.2), (20.6, 33.1)]), 0, 14.2))
    p.append(part(s.ring([(18.9, 34.6), (30.7, 35.2), (30.1, 39.4), (29.9, 39.4), (30.4, 36.4)]), 0, 13.7))
    p.append(part(s.box(30.3, 33.2, 35.6, 39.6), 0, 18.8))
    p.append(part(s.ring([(33.5, 26.4), (47.8, 27.0), (49.7, 29.0), (51.6, 29.3), (50.5, 34.3), (53.1, 34.4),
                          (50.6, 39.7), (36.7, 37.6), (34.0, 37.2), (35.1, 31.3), (32.6, 31.0)]), 0, 12.8))
    p.append(part(s.ring([(39.1, 33.4), (44.1, 34.3), (48.6, 35.1), (49.1, 36.2), (38.8, 34.8)]), 12.8, 14.2))
    p.append(part(s.ring([(39.7, 29.5), (44.7, 30.7), (44.1, 34.3), (39.1, 33.4)]), 12.8, 13.6))
    p.append(part(s.ring([(49.4, 16.4), (59.1, 18.0), (57.5, 27.8), (47.8, 27.0)]), 0, 19.3))
    p.append(part(s.ring([(51.2, 22.1), (52.8, 21.3), (54.5, 22.6), (53.4, 23.5)]), 19.3, 21.4))
    # The bridge from the tower into the front wing's roof, and the low link to the south wing.
    p.append(part(s.box(50.0, 52.0, 9.3, 16.6), 0, 14.8))
    p.append(part(s.ring([(35.4, 37.5), (36.7, 38.2), (35.5, 43.8), (34.1, 43.4)]), 0, 5.1))
    # The canteen on the Singelgracht and its link to the south wing.
    p.append(part(s.ring([(22.0, 60.7), (35.9, 63.0), (34.9, 69.3), (20.9, 67.0)]), 0, 5.9))
    p.append(part(s.ring([(31.7, 56.2), (33.4, 56.2), (32.4, 62.4), (30.6, 62.1)]), 0, 5.4))
    # Its mark: the front wing on the Sarphatistraat, its hipped roof, the pediment and the gateway.
    mark = ['...........',
            '.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Looking south-south-east across the Sarphatistraat at the front wing.
    return {'o': outline, 'p': p, 'v': 161, 'g': mark}
