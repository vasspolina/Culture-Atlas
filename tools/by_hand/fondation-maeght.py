"""Fondation Maeght, 623 chemin des Gardettes, Saint-Paul-de-Vence (Josep Lluis Sert, opened 1964).

From the site plan, ground-floor plan and two sections (1:500, with scale bars) that Silvio d'Ascia Architecture
published for the 2024 extension (ArchDaily), Wikimedia Commons photographs of the entrance front from the lawn and of
the impluvium wing from the garden path, and Esri aerial imagery. The building has two parts joined by a low entrance
hall: to the northwest a three-storey wing, 10 by 29 m, carrying the two U-shaped concrete impluviums; to the southeast
a ring of one-storey galleries round a small garden court, their roofs lined with quarter-cylinder light catchers whose
glazed faces turn towards each other in pairs; the Giacometti courtyard lies open between the two parts. Plan sizes are
measured off the plans and agree with the French cadastre outlines in OpenStreetMap (wing 10.0 by 29.3 m, galleries
29.3 by 34.4 m), which are kept as the outline. Heights are read off the sections above the entrance garden: the wing's
roof 9.5 m, each impluvium a U 6.4 m across and 16 m long, its trough at about 11 m and its lips at 13.4 m; the galleries'
roofs 4.7 m, the light catchers about 2.9 m higher. The site falls to the southwest, so the galleries stand a storey
higher on their downhill side than drawn. Left out: the chapel and the library, which stand apart in the garden; the
Miro labyrinth and the courtyards; the 2024 rooms, which are underground. `along` runs southeast along the entrance
front (bearing 124), `out` runs southwest, away from the entrance garden; the pin is at (0, 0), in the entrance hall.
"""


def draw(h):
    s = h.site(124.2, 43.70087, 7.1149)
    part = h.part
    p = []

    def box(bx0, bx1, by0, by1, base, top):
        """A box given in pixels of the published ground-floor plan (18.96 px a metre), placed on the cadastre."""
        p.append(part(s.box(bx0 / 18.96 - 25.3, bx1 / 18.96 - 25.3, by0 / 18.96 - 12.7, by1 / 18.96 - 12.7), base, top))

    # The impluvium wing: one block to the roof at 9.5 m.
    box(140, 328, 52, 615, 0, 9.5)
    # Its two impluviums, each on a cross wall that rises from the roof, overhanging the wing by 3 m on each side; the
    # U built from strips that climb from the trough to the lips.
    for c in (249, 553):
        box(140, 328, c - 30, c + 30, 9.5, 11.1)
        for w0, w1, z0, z1 in ((0, 19, 11.1, 11.5), (19, 38, 11.3, 11.9), (38, 51, 11.7, 12.6), (51, 61, 12.4, 13.4)):
            if w0 == 0:
                box(80, 386, c - w1, c + w1, z0, z1)
            else:
                box(80, 386, c - w1, c - w0, z0, z1)
                box(80, 386, c + w0, c + w1, z0, z1)
    # The entrance hall between the two parts, with its porches to the garden and to the Giacometti courtyard.
    box(328, 715, 205, 295, 0, 4.5)
    box(450, 545, 150, 205, 0, 3.5)
    box(450, 545, 295, 345, 0, 3.5)
    # The galleries: the front row on the entrance garden, the two sides of the garden court, and the back row.
    R = 4.7
    box(615, 1145, 58, 210, 0, R)
    box(615, 715, 210, 290, 0, R)
    box(615, 790, 290, 475, 0, R)
    box(615, 720, 475, 570, 0, R)
    box(1025, 1080, 210, 350, 0, R)
    box(955, 1080, 350, 570, 0, R)
    box(615, 1160, 568, 718, 0, R)
    box(1080, 1135, 350, 500, 0, R)
    # The light catchers: quarter cylinders, each in two steps, high on the glazed side (+1: towards southeast).
    catchers = [(618, 672, 58, 210, 1), (738, 790, 58, 210, -1), (790, 848, 58, 210, 1), (910, 965, 58, 210, -1),
                (965, 1020, 58, 210, 1), (1085, 1145, 58, 210, -1), (618, 672, 290, 475, 1),
                (618, 672, 568, 718, 1), (815, 868, 568, 718, 1), (1010, 1065, 568, 718, -1), (1105, 1160, 568, 718, -1),
                (1080, 1135, 350, 500, -1)]
    for b0, b1, y0, y1, face in catchers:
        mid = (b0 + b1) / 2
        low, high = ((b0, mid), (mid, b1)) if face > 0 else ((mid, b1), (b0, mid))
        box(low[0], low[1], y0, y1, R, R + 1.9)
        box(high[0], high[1], y0, y1, R, R + 2.9)
    # The ground it covers: the cadastre's three outlines (wing, entrance hall, galleries).
    rings = [[(-7.9, -2.2), (-7.9, -10.0), (-18.0, -10.0), (-17.7, 19.3), (-7.7, 19.4), (-7.8, 2.9)],
             [(-7.9, -2.2), (-7.8, 2.9), (7.5, 3.1), (7.4, -2.0)],
             [(7.5, 3.1), (7.6, 25.1), (36.6, 25.1), (36.4, 17.1), (32.1, 17.2), (32.1, 13.7), (34.7, 13.6), (34.7, 6.1),
              (31.9, 5.9), (31.7, -1.8), (34.8, -1.7), (34.7, -9.3), (7.3, -9.1)]]
    o = [s.ring(r) for r in rings]
    # Its mark: the two impluviums on their walls above the wing, the light-catcher roofs below.
    mark = ['#..#...#..#',
            '####...####',
            '.##.....##.',
            '.##.....##.',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from the southeast, as in the longitudinal section: the galleries in front, the two impluviums end on above.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
