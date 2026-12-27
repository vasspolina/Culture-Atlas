"""Naturhistoriska riksmuseet, the Swedish Museum of Natural History, Frescati, Stockholm (Axel Anderberg, built 1907 to
1916; the domed cinema Cosmonova added 1992).

A brick palace round an open forecourt: a main front 117 m long facing west-southwest, a longer range across each end,
and in the middle a square tower lettered with the museum's name, a round windowed drum on it, a copper dome and a
lantern. A small square tower with a low dome stands at each end of the main front. Behind lie the middle wing on the
tower's axis, a flat-roofed block, the twelve-sided Cosmonova and a separate research building.

Sources: OpenStreetMap relation 3723258 (ways 279947538, 279947536, 4968377: outlines only, four storeys); Flickr
photographs 272274746 (the front square on), 3584166213, 3385352660 and 3356076654 (the front from both sides); an aerial
view (Esri World Imagery) for the roofs, the dome's width and everything behind. Architect and dates: SkyscraperPage;
Cosmonova: Wikipedia.
Added to OpenStreetMap: every height and roof, the tower and dome, the end towers, the divisions of the back buildings.

Published: 53 m to the top (SkyscraperPage, from Google Earth). The rest is estimated from the square-on photograph with
the tower's width as the scale: eaves 21 m, ridge 28.5 m, tower 31.5 m, drum 41 m, dome 47.5 m. The side ranges (18 and
25 m), the end towers (28 and 32 m) and above all the buildings behind (Cosmonova 16 to 20 m, the flat block 15 m, the
research building 19 m, the north annexe 14 m) are looser estimates.

`along` runs north-northwest up the main front from its south end (bearing 343.8); `out` runs east-northeast, into the
building, away from the forecourt.
"""


def draw(h):
    s = h.site(343.8, 59.3682943, 18.0536832)     # the south end of the main front
    part = h.part
    box, ring = s.box, s.ring
    M, X = 58.4, 7.5     # the tower's axis: the middle of the front, and how far behind it the dome stands
    p = [
        # The main front, and the ranges across its ends.
        part(box(-4.0, 117.0, 0, 16.1), 0, 28.5, 7.5, 'gabled'),
        part(ring([(-21.8, -47.0), (-4.0, -46.6), (-4.0, 87.9), (-22.1, 87.5)]), 0, 25.0, 7.0, 'hipped'),
        part(ring([(117.1, -45.8), (133.9, -45.1), (133.2, 24.3), (117.0, 24.3)]), 0, 25.0, 7.0, 'hipped'),
        # The south range's middle, over its own door, and the copper cupola toward its east end.
        part(box(-22.6, -4.0, 1.5, 12.5), 0, 26.0, 5.0, 'gabled'),
        part(s.circle(-12.5, 65.0, 2.6, 12), 22.0, 28.5, 2.5, 'dome'),
        # The north annexe.
        part(ring([(133.4, -0.3), (180.6, 1.1), (180.3, 17.4), (172.3, 17.2), (172.2, 24.9), (133.2, 24.3)]), 0, 14.0),
        # The towers at the ends of the front, with their low domes.
        part(box(-2.4, 8.6, 4.0, 15.0), 0, 28.6), part(s.circle(3.1, 9.5, 4.2, 16), 28.6, 32.2, 3.0, 'dome'),
        part(box(108.2, 119.2, 4.0, 15.0), 0, 28.6), part(s.circle(113.7, 9.5, 4.2, 16), 28.6, 32.2, 3.0, 'dome'),
        # The great tower, its corner turrets, the drum, the dome and the lantern.
        part(box(M - 8.75, M + 8.75, -1.6, 16.4), 0, 31.5),
    ]
    for a in (M - 7.3, M + 7.3):
        for o in (-0.2, 15.0):
            p.append(part(box(a - 1.4, a + 1.4, o - 1.4, o + 1.4), 31.5, 33.4))
    p += [
        part(s.circle(M, X, 8.0, 24), 31.5, 39.8),
        part(s.circle(M, X, 7.2, 24), 39.8, 42.0),
        part(s.circle(M, X, 6.3, 24), 42.0, 47.5, 5.5, 'dome'),
        part(s.circle(M, X, 1.9, 12), 46.4, 50.4),
        part(s.circle(M, X, 1.5, 12), 50.4, 53.0, 2.6, 'cone'),
        # The stone bay over the door, the portal, the steps.
        part(ring([(M - 3.7, -1.6), (M - 2.0, -4.6), (M + 2.0, -4.6), (M + 3.7, -1.6)]), 0, 24.5, 3.0, 'pyramidal'),
        part(box(M - 4.8, M + 4.8, -5.2, -1.6), 0, 11.5),
        part(box(M - 6.5, M + 6.5, -12.0, -5.2), 0, 2.4),
        # Behind: the middle wing on the tower's axis, its square end, the round stair and the glazed lean-to.
        part(box(47.0, 66.0, 16.1, 61.0), 0, 27.0, 7.0, 'hipped'),
        part(ring([(46.4, 60.9), (66.5, 60.9), (66.5, 73.6), (46.4, 73.4)]), 0, 20.0),
        part(s.circle(48.0, 57.0, 3.0, 14), 0, 24.0, 2.5, 'cone'),
        part(box(41.8, 47.0, 18.0, 38.0), 0, 8.0),
        # The flat-roofed block north of it, with its raised middle.
        part(ring([(66.0, 17.0), (93.6, 17.8), (92.7, 73.9), (66.5, 73.6)]), 0, 15.0),
        part(box(70.0, 90.5, 33.0, 49.0), 15.0, 17.5),
        # Cosmonova, twelve-sided under a low cone, and its link.
        part(s.circle(26.5, 52.4, 14.4, 12), 0, 20.0, 4.0, 'cone'),
        part(box(37.0, 46.4, 47.6, 60.8), 0, 13.0),
        # The research building behind the north end.
        part(ring([(117.4, 35.4), (132.2, 35.5), (131.9, 93.5), (117.3, 93.5)]), 0, 19.0, 4.5, 'hipped'),
        part(ring([(109.5, 82.4), (123.0, 82.4), (122.9, 116.5), (109.3, 116.5)]), 0, 19.0, 4.5, 'hipped'),
    ]
    main = ring([(-0.0, 0), (M - 8.75, 0), (M - 8.75, -5.2), (M + 8.75, -5.2), (M + 8.75, 0), (116.7, 0), (117.1, -45.8),
                 (133.9, -45.1), (133.3, -0.5), (180.6, 1.1), (180.3, 17.4), (172.3, 17.2), (172.2, 24.9), (117.2, 24.3),
                 (116.9, 15.9), (93.6, 17.8), (92.7, 73.9), (46.4, 73.4), (46.4, 60.9), (39.2, 60.7), (36.3, 63.0), (30.1, 66.8),
                 (22.8, 66.0), (16.7, 62.1), (13.2, 56.6), (13.2, 48.3), (16.6, 41.9), (22.8, 38.1), (30.7, 38.6), (36.8, 42.8),
                 (40.4, 47.6), (46.6, 47.6), (47.0, 38.0), (41.8, 38.0), (41.8, 18.0), (46.8, 16.0), (-4.0, 16.2), (-4.0, 87.9),
                 (-22.1, 87.5), (-21.5, 6.9), (-20.0, -47.0), (-4.0, -46.6)])
    back = ring([(117.5, 35.4), (132.2, 35.5), (131.9, 93.5), (123.0, 93.5), (122.9, 116.5), (109.3, 116.5), (109.5, 82.4), (117.3, 82.4)])
    # Its mark: the lantern, the dome on its drum, the square tower and the long front.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # From the forecourt, square to the front.
    return {'o': [main, back], 'p': p, 'v': 72, 'g': mark}
