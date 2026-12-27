"""Konya Eregli Museum, Ataturk Caddesi 116, Eregli: a single-storey museum in a garden of tall cedars, begun in 1967 and
finished in 1978 (Ministry of Culture page). A square main block under a tiled hipped roof, with a lower roof along its
front, and a gabled wing standing forward at the north end. Closed since July 2023 while it is strengthened.

The outline is OpenStreetMap's; the record's pin stood about 43 m to the west, in the garden near the street. The front
was seen in one photograph (gezicini.com) and the roofs from above on Esri's satellite picture. The heights are worked
out from the photograph with the front door taken as 2.4 m high: front eaves 3.6 m, ridge about 6.8 m, wing 5 m. They
are estimates. The back and the sides are hidden by trees and were not seen.
`along` runs south down the front (172 degrees); `out` runs west, towards the garden and the street.
"""


def draw(h):
    s = h.site(172, 37.515945, 34.047764)
    part, box = h.part, s.box
    p = [
        part(box(-8.3, 8.3, -9.5, 9.6), 0, 3.5),
        part(box(-8.3, 8.3, -9.5, 6.4), 3.5, 4.9),                       # the main block stands a step higher
        part(box(-8.8, 8.8, -10, 6.8), 4.9, 6.8, 1.8, 'hipped'),
        part(box(-8.8, 8.8, 6.4, 10.1), 3.5, 4.7, 1.0, 'skillion'),      # the lower roof along the front
        part(box(-12.4, -5.1, 5.1, 15.1), 0, 3.4),                       # the wing standing forward
        part(box(-12.7, -4.8, 5, 15.4), 3.4, 5, 1.5, 'gabled'),
        part(box(-9, -8.2, 9.4, 10.2), 4.2, 5.4),                        # chimneys
        part(box(1.6, 2.4, 7.6, 8.4), 4, 5.2),
        part(box(-4.2, -0.8, 9.6, 10.6), 0, 0.15),                       # the doorstep
    ]
    p[3][5] = 262
    outline = [(-12.4, 15.1), (-12.4, 5.1), (-8.3, 5.1), (-8.3, -9.5), (8.3, -9.5), (8.3, 9.6), (-5.1, 9.6), (-5.1, 15.1)]
    # The gabled wing on the left, the two-stepped tiled roof on the right.
    mark = ['.....#####.',
            '.#..#######',
            '###........',
            '###########',
            '###########',
            '#.###.##.##',
            '#.###.##.##',
            '#####.#####']
    return {'o': [s.ring(outline)], 'p': p, 'v': 75, 'g': mark}
