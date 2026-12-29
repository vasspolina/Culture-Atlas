"""Kodansha Noma Memorial Museum, Sekiguchi, Tokyo (museum since April 2000): a low white house under a red tile roof.

It is the former house of the publisher's president. It has been closed since July 2019 with rebuilding announced; the
museum's site gives no date, and the old house still stands in every dated aerial picture up to the latest one
(Esri Wayback, December 2026 release), so the old house is drawn.
Measured: outline, 6.9 m middle height and 9.3 m top from the city's 3D model (Project PLATEAU, 2025). The roofs are placed
from the aerials of Japan's mapping agency and Esri. Photographs show the south-east entrance side only. Estimated from
them: eaves 6.2 m, terrace 3.9 m, entrance recess and steps. The lower north-east wing (ridges at 5.8 m) is simplified.
`along` runs north-east with the entrance side (40 degrees), `out` runs south-east, towards the forecourt.
"""


def draw(h):
    s = h.site(40, 35.714, 139.72502778)
    p = [
        h.part(s.box(-16.8, 13.2, -6.4, 6.7), 0, 6),
        h.part(s.box(-17.8, 14.2, -7.4, 7.7), 6, 9.3, 3.1, 'hipped'),
        # the terrace round the south-west end, with the door cut into it
        h.part(s.ring([(-20.1, 2.4), (-16.8, 2.4), (-16.8, 6.7), (-2.7, 6.7), (-2.7, 12.1), (-5.6, 12.1), (-5.6, 9), (-10, 9), (-10, 12.1), (-20.1, 12.1)]), 0, 2.9),
        h.part(s.ring([(-20.1, 2.4), (-16.8, 2.4), (-16.8, 6.7), (-1.9, 6.7), (-1.9, 12.6), (-20.1, 12.6)]), 2.9, 3.9),
        h.part(s.box(-10, -2, 12.1, 13), 0, 0.5),
        h.part(s.box(-10, -2, 13, 13.9), 0, 0.25),
        # the lower wing round its small yard
        h.part(s.ring([(13.2, -10.4), (25.1, -10.4), (25.1, -6), (26, -6), (26, 5.8), (13.2, 5.8)]), 0, 3.6),
        h.part(s.box(13.2, 26.5, -0.8, 6.4), 3.6, 5.8, 2, 'hipped'),
        h.part(s.box(12.6, 25.6, -11.1, -5), 3.6, 5.8, 2, 'hipped'),
        h.part(s.box(19.2, 25.2, -14.4, -10.4), 0, 3.6),
    ]
    mark = ['..#######..',
            '.#########.',
            '###########',
            '..#.###.#..',
            '########...',
            '########.##',
            '###..###.##',
            '###..######']
    outline = [(-20.1, 2.4), (-17.8, 2.4), (-17.8, -7.4), (12.6, -7.4), (12.6, -11.1), (19.2, -11.1), (19.2, -14.4), (25.2, -14.4),
               (25.2, -6.6), (26.5, -6.6), (26.5, 6.4), (14.2, 6.4), (14.2, 7.7), (-2.7, 7.7), (-2.7, 12.1), (-20.1, 12.1)]
    return {'o': [s.ring(outline)], 'p': p, 'v': 322, 'g': mark}
