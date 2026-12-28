"""Schlesisches Museum zu Görlitz: the Schönhof (Renaissance, from 1526) on the corner of Brüderstrasse and Untermarkt, and behind it the
glass-roofed hall, the Mittelhaus and the house on the Fischmarkt (both 1832), one row from street to street. Dates: the museum's
site. The museum's offices at Untermarkt 4, two houses along, are not drawn.

Measured: Saxony's open 1 m lidar surface (DOM1), LoD2 building model and 20 cm aerial. Heights are above the Brüderstrasse,
202 m above the sea: Schönhof's street range eaves 13.8 m and ridge 21.6, its rear range ridge 19.5, corner house ridge 18.2,
glass roof 12 to 13.1, Mittelhaus eaves 11 and ridge 16.8, Fischmarkt house eaves 10.8 and ridge 17.
Photographs seen: the corner from the Untermarkt, the Brüderstrasse and above, and town aerials (Bing image search thumbnails).
The Mittelhaus and the Fischmarkt house were seen from the air only.
Estimated: the corner oriel and the arcade under the corner house, the ridge turret's stages (the lidar gives 24.3 m near its top), and the
low links in the court between the last two houses.
Left out: gable scrolls, dormers, and a flat-roofed annexe west of the Mittelhaus that may belong to a neighbour.

Frame: h.site(72, 51.15611314, 14.99059796): `along` runs east-north-east with the Brüderstrasse front, `out` south-south-east
towards the Fischmarkt.
"""


def draw(h):
    s = h.site(72, 51.15611314, 14.99059796)
    N, E, S, W = 342, 72, 162, 252

    def lean(pts, top, fall, bearing, base=0):
        q = h.part(s.ring(pts), base, top, fall, 'skillion')
        q[5] = bearing
        return q

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    P = [
        # corner house over its open arcade
        h.part(s.box(-2.9, 3.8, 1.7, 12), 4.6, 18.2, 5.2, 'gabled'),
        h.part(s.box(-3, -1.6, 1.6, 3), 0, 4.6),                             # corner pier
        h.part(s.box(2.9, 3.8, 1.7, 2.9), 0, 4.6),
        h.part(s.box(-2.9, 3.8, 6.8, 8), 0, 4.6),                            # the arcade's back wall
        h.part(s.circle(-2.5, 2.4, 1.9, 8), 5, 13.4),                        # corner oriel
        h.part(s.circle(-2.5, 2.4, 1.9, 8), 13.4, 15, 1.6, 'dome'),
        h.part(s.box(-.4, 1.4, 3.6, 5.4), 16.5, 20.8),                       # ridge turret
        h.part(s.circle(.5, 4.5, 1.2, 8), 20.8, 22.3, 1.5, 'dome'),
        h.part(s.circle(.5, 4.5, .5, 8), 22, 23.6),
        h.part(s.circle(.5, 4.5, .7, 8), 23.6, 25, 1.4, 'cone'),
        # street range
        lean([(-15.9, 8.7), (-2.8, 7.6), (3.8, 7.5), (3.8, 15.5), (-15.9, 15.5)], 21.6, 7.8, N),
        lean(box(-15.9, 3.8, 15.5, 22.1), 21.6, 5, S),
        # rear range, with a glazed light well at its west end
        h.part(s.box(-15.9, -10.8, 22.1, 28.3), 0, 13),
        lean(box(-10.8, 3.6, 22.1, 28.3), 19.5, 5.6, N),
        lean(box(-15.9, 3.6, 28.3, 33.4), 19.5, 5.6, S),
        lean([(-15.7, 33.4), (3.3, 33.4), (2.9, 40.6), (-15.9, 40.2)], 13.1, 1.1, S),   # glass-roofed hall
        # Mittelhaus
        lean([(-15.9, 40.2), (2.9, 40.6), (2.7, 46.6), (-16.1, 46.6)], 16.8, 5.8, N),
        lean([(-16.1, 46.6), (2.7, 46.6), (2.5, 54), (-16.3, 53.6)], 16.8, 5.8, S),
        # links in the court
        h.part(s.box(-18.2, -14.6, 53.5, 57.3), 0, 8.7),
        h.part(s.box(-3, 2.6, 53.8, 57.3), 0, 8.7),
        h.part(s.box(-9.6, -6.2, 53.6, 62), 0, 3.6),
        # Fischmarkt house: two rear wings that lean to the court, and the range along the street
        lean(box(-18.5, -9.6, 57.3, 66), 13, 6, E),
        lean(box(-6.2, 2.7, 57.3, 66), 13, 6, W),
        lean(box(-18.5, 2.7, 64.6, 71.6), 17, 6.2, N),
        lean([(-18.5, 71.6), (2.7, 71.6), (2.7, 78), (-18.5, 79)], 17, 6.2, S),
    ]
    o = s.ring([(-3.1, 1.6), (3.8, 1.6), (3.8, 22.1), (3.6, 33.4), (3.3, 33.4), (2.9, 40.6), (2.5, 54), (2.7, 57.3), (2.7, 78), (-18.5, 79),
                (-18.2, 53.5), (-16.3, 53.6), (-15.9, 40.2), (-15.9, 8.7), (-2.9, 7.6)])
    return {
        'o': [o],
        'p': P,
        'v': 140,
        'g': ['...#.......',
              '...#.......',
              '..###......',
              '.#####.####',
              '.##########',
              '#######.#.#',
              '#######.#.#',
              '###########',
              '#######.#.#',
              '#..#..#####',
              '#..#..#####'],
    }
