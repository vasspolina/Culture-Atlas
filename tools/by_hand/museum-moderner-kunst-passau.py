"""Museum Moderner Kunst Woerlen, Passau: four old town houses between Braeugasse and the Danube, joined into one, restored in the
late 1980s by the architect Hanns Egon Woerlen and opened as a museum in June 1990; the Cafe Museum is in its basement
(tourism.passau.de).

From the lane it is one long plain front of four storeys that bends in the middle, under a level cornice. Behind the cornice the houses
keep their own low hipped roofs, side by side with gutters between them, two towards the lane and three towards the river. Over the
court in the middle stands a higher hipped roof, with a small open light well behind it.

Measured: walls, gutters and ridges (Bavaria's open building model and 20 cm surface model, with the aerial of the same survey).
Heights are above the lane: eaves and gutters 12.2 m, ridges 13.7 to 13.9, court roof 15.4. The quay behind lies 3.2 m lower than the
lane, so the river front is really that much taller. Seen in photographs: the lane front. Known only from the aerial and
the measurements: the river side and the roofs. Estimated: the place and size of the small bay on the front.
Left out: banners, cafe terrace, skylights, a cross slope on the west roof.

`along` runs east-south-east (bearing 111) with the lane, `out` runs south-south-west, towards the lane.
"""


def draw(h):
    B = 111
    s = h.site(B, 48.57452, 13.47281)
    b, r, part = s.box, s.ring, h.part

    def lean(pts, top, fall):
        """A roof slope from the gutter level up to `top`; fall 0 = along, 90 = out."""
        q = part(r(pts), 12.2, top, round(top - 12.2, 1), 'skillion')
        q[5] = (B + fall) % 360
        return q

    walls = [(-12.5, 10.5), (-12.1, -5.2), (-10.9, -5.2), (-9.9, -17.8), (-4.5, -17.0), (2.0, -16.1), (1.9, -15.1), (9.1, -14.8), (10.6, -14.7),
             (11.2, 10.3), (2.4, 10.9)]
    body = part(r(walls), 0, 12.2)
    body[0].append(b(-1.8, 4.5, -4.6, -2.4))                                                  # the light well
    p = [body,
         part(b(3.7, 5.9, 10.4, 11.6), 4.2, 7.4),                                            # the bay on the front
         # towards the river
         lean([(-9.9, -17.8), (-7.1, -15.8), (-8.0, -5.2), (-10.9, -5.2)], 13.7, 184),
         lean([(-7.1, -15.8), (-4.5, -17.0), (-5.4, -5.0), (-8.0, -5.2)], 13.7, 4),
         lean([(-9.9, -17.8), (-4.5, -17.0), (-7.1, -15.8)], 13.7, 278),
         lean([(-4.5, -17.0), (-1.0, -14.5), (-1.8, -4.8), (-5.4, -5.0)], 13.7, 184),
         lean([(-1.0, -14.5), (2.0, -16.1), (1.1, -4.7), (-1.8, -4.8)], 13.7, 4),
         lean([(-4.5, -17.0), (2.0, -16.1), (-1.0, -14.5)], 13.7, 278),
         lean([(1.9, -15.1), (5.7, -12.8), (5.1, -4.6), (1.1, -4.7)], 13.7, 184),
         lean([(5.7, -12.8), (9.1, -14.8), (8.2, -4.6), (5.1, -4.6)], 13.7, 4),
         lean([(1.9, -15.1), (9.1, -14.8), (5.7, -12.8)], 13.7, 272),
         # towards the lane
         lean([(-12.5, 10.5), (-12.1, -5.2), (-6.0, -5.0), (-6.3, 7.5)], 13.9, 181),
         lean([(-6.0, -5.0), (-6.3, 7.5), (.2, 10.9), (.4, 2.6), (-1.9, 2.6), (-1.8, -4.8)], 13.9, 1),     # stops at the court
         lean([(-12.5, 10.5), (.2, 10.9), (-6.3, 7.5)], 13.9, 92),
         lean([(.2, 10.9), (4.2, 8.3), (4.4, 2.6), (.4, 2.6)], 13.7, 181),
         lean([(4.6, -4.6), (4.2, 8.3), (7.8, 10.6), (8.2, -4.6)], 13.7, 1),
         lean([(.2, 10.9), (7.8, 10.6), (4.2, 8.3)], 13.7, 88),
         part(b(-1.9, 4.4, -2.4, 2.6), 12.2, 15.4, 1.2, 'hipped')]                            # over the court
    # Its mark: the bent lane front with its rows of windows, arched door and bay.
    mark = ['....###....',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#######...#',
            '#.#.###.#.#',
            '#######...#',
            '#.#...#.#.#',
            '###...#####']
    # From the lane, a little from the east, as it is photographed.
    return {'o': [r(walls)], 'p': p, 'v': 350, 'g': mark}
