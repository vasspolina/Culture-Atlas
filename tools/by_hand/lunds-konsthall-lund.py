"""Lunds Konsthall, Mårtenstorget 3B, Lund (Klas Anshelm, opened 21 September 1957; a gift of Gamla Sparbanken to
the city).

A low brick block round a small glazed inner court. Its south front, on Mårtenstorget, is a long almost blind wall
of red brick under a thin metal eave, with the copper-clad door lettered LUNDS KONSTHALL, tall glazed strips at both
ends and one window band beside the older house to the east (Mårtenstorget 5). Behind that wall the big hall rises
under a pitched metal roof with glazed bands on both slopes; the rooms round the court are lower, with floor-to-ceiling
glass on the court side.

Sources: OpenStreetMap (relation 1364131, "Lunds Konsthall": the outer ring and the inner court, taken as they are);
Swedish Wikipedia; Wikimedia Commons photographs "Lunds_konsthall_05.JPG" and "Klas_Anshelm_1957_Lunds_konsthall_01.jpg"
(the front from the square), "Konsthall.jpg" (the door), "Klas_Anshelm_1957_Lunds_konsthall_02.jpg" (the court
gallery) and "..._03.jpg" (the big hall under its glazed pitched roof, with a balcony). No aerial view was seen.

Published: architect, date. Plan from the mapped outline. Estimated: the front wall 8.5 m (people on the bench give
the scale), the hall's ridge 13 m, the wings round the court 7.5 m. The 1.3 m jog the outline makes at the entrance end of the front is kept in
the outline but not raised: the photographs show the door flush in the wall. That the
hall fills the whole band between the square and the court, with its ridge running along the square, is read from the
roof seen rising behind the front and from the interior view; the wings' roofs are taken as flat.

`along` runs east (bearing 87.5), along the front on Mårtenstorget; `out` runs south, towards the square, so the front
stands at out = 19 and the court spans along 3.3 to 16.4, out -5 to 6.6. The pin is in the west wing, beside the court.
"""

FRONT = 8.5      # the brick front on the square
RIDGE = 13.0     # the big hall's ridge
WING = 7.5       # the rooms round the court


def draw(h):
    s = h.site(87.5)
    P = h.part
    outer = s.ring([(-3.0, 8.9), (-3.2, 5.1), (-3.7, -12.4), (1.6, -12.7), (21.5, -13.3), (22.2, -8.4), (22.8, -8.5),
                    (22.8, -4.7), (20.8, -4.8), (20.5, 6.5), (22.9, 6.6), (22.7, 19.2), (5.8, 19.1), (5.7, 20.4),
                    (3.0, 20.2), (3.1, 19.1), (-1.5, 18.9), (-1.5, 12.4), (-3.0, 12.4)])
    parts = [
        # the big hall behind the front on the square, gabled, ridge along the square
        P(s.box(-1.5, 22.8, 6.6, 19.1), 0, RIDGE, RIDGE - FRONT, 'gabled'),
        # west wing, by the court (the pin stands here)
        P(s.ring([(-3.2, 6.6), (3.3, 6.6), (3.3, -12.6), (-3.7, -12.4)]), 0, WING),
        P(s.box(-3.0, -1.5, 6.6, 12.4), 0, WING),
        # north wing
        P(s.ring([(3.3, -12.6), (21.5, -13.3), (22.2, -8.4), (20.8, -5.0), (3.3, -5.0)]), 0, WING),
        P(s.box(20.8, 22.8, -8.5, -4.7), 0, WING - 1.5),
        # east wing, by the court
        P(s.box(16.4, 20.7, -5.0, 6.6), 0, WING),
    ]
    g = [
        '...........',
        '..#######..',
        '.#########.',
        '###########',
        '#.........#',
        '#.........#',
        '#..###....#',
        '#..#.#....#',
        '#..#.#....#',
        '###########',
    ]
    return {'o': [outer], 'p': parts, 'v': 358, 'g': g}
