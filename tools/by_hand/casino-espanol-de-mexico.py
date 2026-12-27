"""Casino Espanol de Mexico, Isabel la Catolica 29, Mexico City (Emilio Gonzalez del Campo, opened 1905; the portal is
dated 1903).

A stone street palace: shops and a mezzanine under a tall main floor with a row of columns and arched windows, a
balcony and a curved pediment with the club's name over the portal in the middle, and a small battlemented turret over
each end bay. Photographs seen: the middle and the north half of the front by day, the south half by night (Flickr);
the main patio and its stained glass from inside (Food and Pleasure, Flickr); satellite (Esri World Imagery).

Plan: OpenStreetMap way 1422209375, kept. It leaves out the south end bay (3.7 m), which the map gives to a narrow
neighbour; the photographs show it as part of the same symmetrical front, so it is drawn here, 5 m deep. The patio,
light wells and wings are placed from the satellite picture. Estimated from the photographs, scaled by the 5 m middle
bay: main floor at 10 m, cornice 17 m, parapet 18.2 m, pediment and turrets 20.8 m. The rear roofs (16 m) and the glass
over the patio, seen only to lie lower than them, are guesses.

`along` runs north (bearing 7) up the front from the mapped south-east corner; `out` runs east, to the street, so the
building lies at negative `out`.
"""
F = 17.0


def draw(h):
    s = h.site(7, 19.4328612, -99.1364228)
    P = h.part
    way = [(-99.1368, 19.4329187), (3.1, 21.2), (2.4, 21.3), (2.9, 24.8), (6.8, 24.1), (6.3, 20.7), (19.6, 18.6), (20.9, 29.2), (44.4, 26.7), (45.1, 26.5),
           (44.5, 22.9), (43.4, 23.1), (41.8, 10.8), (42.9, 10.6), (42.3, 5.7), (41.2, 5.9), (39.6, -6.4), (19.2, -3.6), (19.2, -3.2)]
    k = 111320 * 0.94304
    o = [list(way[0])] + [[round(way[0][0] + e / k, 6), round(way[0][1] + n / 111320, 6)] for e, n in way[1:]]
    o[17:17] = [s.at(0, 0.8), s.at(-3.7, 0.8), s.at(-3.7, -5), s.at(0, -5)]     # the south end bay
    o.append(o[0])
    c = 14.8                                                        # the portal's axis
    p = [
        P(s.box(0, 33.3, -17, 0), 0, F),                            # front range
        P(s.box(-3.7, 0, -5, 0.6), 0, F),                           # south end bay
        P(s.box(29.6, 33.3, -5, 0.9), 0, F),                        # north end bay
        P(s.box(-3.7, 33.3, 0, 0.7), 9.6, 10.1),                    # ledge under the main floor
        P(s.box(-0.1, 29.7, -0.6, 0.5), F - 0.6, F),                # cornice
        P(s.box(0, 29.6, -0.7, 0), F, 18.2),                        # parapet
        # the middle bay: portal, balcony, pediment
        P(s.box(c - 2.7, c - 1.6, 0, 0.8), 0, F),
        P(s.box(c + 1.6, c + 2.7, 0, 0.8), 0, F),
        P(s.box(c - 1.6, c + 1.6, 0, 0.6), 6.3, 9.2),
        P(s.ring([(c - 2.5, 0), (c - 2.2, 1.2), (c - 1.2, 1.8), (c + 1.2, 1.8), (c + 2.2, 1.2), (c + 2.5, 0)]), 9.2, 11.2),
        P(s.box(c - 2.7, c + 2.7, -1.2, 0.7), F, 19.4),
        P(s.box(c - 2.9, c + 2.9, -1.2, 0.9), 19.4, 19.8),
        P(s.box(c - 2.3, c + 2.3, -1.0, 0.6), 19.8, 20.4),
        P(s.box(c - 1.3, c + 1.3, -1.0, 0.6), 20.4, 20.8),
        # behind the front
        P(s.box(1, 5.5, -40, -17), 0, 16),                          # wings round the patio
        P(s.box(15.5, 21, -40, -17), 0, 16),
        P(s.box(5.5, 15.5, -40, -37), 0, 16),
        P(s.box(5.5, 15.5, -24, -17), 0, 14),                       # stair and light wells, a little lower
        P(s.box(5.5, 15.5, -37, -24), 0, 12.5),                     # the patio under its glass
        P(s.box(7.5, 13, -35, -25.5), 12.5, 14, 1, 'hipped'),
        P(s.box(22, 32.6, -23, -17), 0, 16),                        # north wing
    ]
    for a in (0.2, 3.9, 6.6, 9.3, 20.3, 23, 25.7, 29.4):            # piers on the parapet, columns below them
        p.append(P(s.box(a - 0.35, a + 0.35, -0.7, 0.5), F, 18.5))
        p.append(P(s.box(a - 0.35, a + 0.35, 0, 0.5), 10.1, F - 0.6))
    for a in (-3.7, 29.6):                                          # the battlemented turrets
        p.append(P(s.box(a, a + 3.7, -3, 0.8), F, 19.9))
        for i in range(4):
            p.append(P(s.box(a + 0.1 + i * 0.95, a + 0.75 + i * 0.95, 0.1, 0.8), 19.9, 20.7))
    return {
        'o': [o],
        'p': p,
        'v': 277,
        'g': [
            '#.#.....#.#',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '####...####',
            '#.##...##.#',
        ],
    }
